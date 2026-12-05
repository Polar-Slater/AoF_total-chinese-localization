import java.io.*;
import java.lang.reflect.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import com.aof.domain.GameObject;
import com.aof.domain.helper.GameObjectHelper;
import com.aof.domain.campaign.CampaignTransferableData;
import com.aof.domain.campaign.command.ChangeUnitNameCommand;
import com.aof.engine.campaign.CampaignEngine;
import com.aof.text.factory.I18nMessagesFactory;

/** Isolated investigation, NOT a mod or engine patch. Synthetic display labels
 * exercise separation of rendering from identity for the audited name set.
 * All objects, localization caches and serialization buffers stay in memory.
 */
public class CheckScriptedDisplayNames {
    static void require(boolean value, String message) {
        if (!value) throw new AssertionError(message);
    }

    static GameObject unit(long id, String name) {
        GameObject unit = new GameObject(id);
        unit.setType("displaynameprobe");
        unit.setRace("DisplayNameProbeRace");
        unit.setOriginalName("测试单位类型");
        unit.setName(name);
        unit.setCanBeRenamed(false);
        return unit;
    }

    // Proposed presentation boundary only. Production use would also require
    // campaign/type context and explicit provenance for user-renamed units.
    static String proposedDisplay(GameObject unit, String locale, Map<String,String> names) {
        String raw = unit.getName();
        return "zh".equals(locale) && !unit.canBeRenamed() ? names.getOrDefault(raw, raw) : raw;
    }

    static byte[] serialize(GameObject unit) throws Exception {
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        try (ObjectOutputStream out = new ObjectOutputStream(buffer)) { out.writeObject(unit); }
        return buffer.toByteArray();
    }

    static GameObject restore(byte[] bytes) throws Exception {
        try (ObjectInputStream in = new ObjectInputStream(new ByteArrayInputStream(bytes))) {
            return (GameObject)in.readObject();
        }
    }

    static void renameProbe(String old, String next) throws Exception {
        GameObject unit = unit(9001, old);
        CampaignTransferableData data = new CampaignTransferableData();
        data.setTeamGameObjects(new GameObject[]{unit});
        data.setExtraGameObjects(new GameObject[0]);
        CampaignEngine engine = (CampaignEngine)Proxy.newProxyInstance(
            CampaignEngine.class.getClassLoader(), new Class<?>[]{CampaignEngine.class},
            (proxy, method, args) -> {
                if (method.getName().equals("getCampaignData")) return data;
                throw new AssertionError("Unexpected engine call: " + method.getName());
            });
        proposedDisplay(unit, "zh", Map.of(old, "测试中文名", next, "测试新中文名"));
        new ChangeUnitNameCommand(old, next).execute(engine);
        require(next.equals(unit.getName()), "Original rename should still work: " + old);
        require("测试新中文名".equals(proposedDisplay(unit, "zh", Map.of(next, "测试新中文名"))), "Display must reflect script rename");
        unit.setName("直接改成中文");
        new ChangeUnitNameCommand(old, next).execute(engine);
        require("直接改成中文".equals(unit.getName()), "Translated identity unexpectedly matched old English name");
    }

    @SuppressWarnings("unchecked")
    public static void main(String[] args) throws Exception {
        if (args.length != 1) throw new IllegalArgumentException("Usage: audited-name-list.txt");
        com.aof.feature.manager.FeatureManager.initializeEmpty("unused-display-name-probe");
        List<String> names = Files.readAllLines(Path.of(args[0]), StandardCharsets.UTF_8);
        require(names.size() == 70 && new HashSet<>(names).size() == 70, "Expected 70 audited names");
        Map<String,String> labels = new HashMap<>();
        for (int i = 0; i < names.size(); i++) labels.put(names.get(i).replace('_', ' '), "测试显示名" + (i + 1));
        int identityBreaks = 0, bilingualBreaks = 0, serializations = 0;
        for (int i = 0; i < names.size(); i++) {
            String token = names.get(i), raw = token.replace('_', ' '), label = labels.get(raw);
            GameObject unit = unit(i + 1, raw);
            require(GameObjectHelper.matchesGameObject(token, unit), "Original matcher: " + token);
            byte[] before = serialize(unit);
            require(label.equals(proposedDisplay(unit, "zh", labels)), "Chinese display: " + token);
            require(raw.equals(proposedDisplay(unit, "en", labels)), "English display: " + token);
            require(raw.equals(proposedDisplay(unit, "de", labels)), "Fallback display: " + token);
            require(raw.equals(unit.getName()) && GameObjectHelper.matchesGameObject(token, unit), "Rendering changed identity");
            require(Arrays.equals(before, serialize(unit)), "Rendering altered serialized data");
            GameObject restored = restore(before);
            require(raw.equals(restored.getName()) && GameObjectHelper.matchesGameObject(token, restored), "Object round trip changed identity");
            require(label.equals(proposedDisplay(restored, "zh", labels)), "Display after object round trip");
            serializations++;
            unit.setName(label);
            if (!GameObjectHelper.matchesGameObject(token, unit)) identityBreaks++;
            unit.setName(label + " (" + raw + ")");
            if (!GameObjectHelper.matchesGameObject(token, unit)) bilingualBreaks++;
            // Player-renamable units and unmapped names must remain untouched.
            unit.setName(raw);
            unit.setCanBeRenamed(true);
            require(raw.equals(proposedDisplay(unit, "zh", labels)), "Player-renamable name overwritten");
            unit.setCanBeRenamed(false);
            unit.setName("玩家自定义名字");
            require("玩家自定义名字".equals(proposedDisplay(unit, "zh", labels)), "Unmapped custom name overwritten");
        }
        require(identityBreaks == 70, "Expected all isolated name matches to break on direct renaming");
        require(bilingualBreaks == 70, "Bilingual stored names must not be treated as preserved identities");
        renameProbe("Edward", "Sir Edward");
        renameProbe("Nazell", "Zellan");

        // Normal unit-type i18n is not an independent custom-name display field.
        Field cacheField = I18nMessagesFactory.class.getDeclaredField("_cacheLocaleMessages");
        cacheField.setAccessible(true);
        Map<String,HashMap<String,String>> cache = (Map<String,HashMap<String,String>>)cacheField.get(null);
        cache.put("zh", new HashMap<>(Map.of("game.object.displaynameprobe.name", "测试单位类型",
                                           "game.object.displaynameprobe.description", "测试说明")));
        Field locale = I18nMessagesFactory.class.getDeclaredField("currentLocale");
        locale.setAccessible(true);
        locale.set(null, "zh");
        GameObject krill = unit(9002, "Krill");
        I18nMessagesFactory.i18nGameObject(krill);
        require("测试单位类型".equals(krill.getName()), "Unexpected type i18n behavior");
        krill.setName("Krill"); // GiveUnitCommand applies an explicit name after factory creation.
        require("Krill".equals(krill.getName()) && krill.getInfoName().startsWith("Krill"), "Unexpected custom-name localization");
        System.out.println("PASS: 70 name-only matches break when the stored name is directly translated.");
        System.out.println("PASS: bilingual stored names also break all 70 isolated name-only matches.");
        System.out.println("PASS: display-only prototype preserves all 70 raw identities and serialized object bytes across zh/en/fallback.");
        System.out.println("PASS: " + serializations + " in-memory object round trips; player-renamable and unknown-name fallbacks preserved.");
        System.out.println("PASS: both actual engine rename commands work with unchanged identities and do not match translated identities.");
        System.out.println("PASS: normal type i18n replaces the stored name; subsequent scripted naming bypasses it.");
        System.out.println("LIMIT: prototype has no installed UI hook; object serialization is not a full campaign-save compatibility test.");
    }
}
