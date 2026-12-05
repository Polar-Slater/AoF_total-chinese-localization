import java.nio.file.*;
import java.io.*;
import java.util.*;
import com.aof.text.factory.I18nMessagesFactory;

/** Checks the XML-derived Sandworm keys using the installed engine's key functions.
 * Does not start a game, load a save, or test resource discovery/precedence.
 */
public class CheckOpenCampaignKeys {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) throw new IllegalArgumentException("Usage: CheckOpenCampaignKeys.java package-root");
        // Initialize in memory only; do not read or save the player's configuration.
        com.aof.feature.manager.FeatureManager.initializeEmpty("unused-open-campaign-key-probe");
        Properties p = new Properties();
        try (InputStream in = Files.newInputStream(Path.of(args[0], "com/aof/resource/text/i18n/owsandwormcampaign-zh.properties"))) {
            p.load(in);
        }
        var prefixMethod = I18nMessagesFactory.class.getDeclaredMethod("getCampaignObjectI18nPrefix", String.class);
        prefixMethod.setAccessible(true);
        String prefix = (String) prefixMethod.invoke(null, "owsandwormcampaign");
        if (!prefix.equals("owsandwormcampaign.")) throw new AssertionError(prefix);
        Set<String> keys = new HashSet<>();
        keys.add(I18nMessagesFactory.computeCampaignObjectTitleI18nKey(prefix));
        keys.add(I18nMessagesFactory.computeCampaignObjectDescriptionI18nKey(prefix));
        String level = prefix + "LevelStart01.";
        keys.add(I18nMessagesFactory.computeLevelObjectTextI18nKey(level));
        keys.add(I18nMessagesFactory.computeLevelObjectSelectionTextI18nKey(level));
        for (int i = 0; i < 3; i++) {
            keys.add(I18nMessagesFactory.computeConversationObjectNameI18nKey(level + "conversations.", i));
            keys.add(I18nMessagesFactory.computeConversationObjectTextI18nKey(level + "conversations.", i));
        }
        keys.add(I18nMessagesFactory.computeTriggerObjectTextI18nKey(
            I18nMessagesFactory.getTriggerObjectI18nPrefix(level, "on-select-1")));
        keys.add(I18nMessagesFactory.computeLevelObjectTextI18nKey(prefix + "LevelDefeat."));
        Set<String> actual = new HashSet<>();
        for (String k : p.stringPropertyNames()) {
            if (!Set.of("LOCALE", "CAMPAIGN").contains(k)) actual.add(prefix + k);
        }
        if (!keys.equals(actual) || keys.size() != 12) throw new AssertionError("Engine/translation key mismatch");
        System.out.println("PASS: all 12 Sandworm content keys match the engine's campaign localization key functions.");
    }
}
