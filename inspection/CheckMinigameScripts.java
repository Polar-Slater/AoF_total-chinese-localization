import java.nio.file.*;
import java.io.*;
import java.lang.reflect.*;
import java.util.*;
import javax.xml.parsers.*;
import org.w3c.dom.*;
import com.aof.text.factory.I18nMessagesFactory;
import com.aof.domain.campaign.processor.ScriptProcessor;

/** Runs generated display expressions in the actual engine, with in-memory
 * localization caches. Does not start gameplay or read/write player saves.
 * Fixture generation: inspection/check_minigames.py.
 */
public class CheckMinigameScripts {
    private static Field localeField;
    private static String evaluate(String locale, String script, Map<String,String> vars) throws Exception {
        localeField.set(null, locale);
        // Strict mode intentionally rejects fallback; production mode permits it.
        I18nMessagesFactory.raiseErrorOnWrongMessage = !locale.equals("de");
        // CampaignTransferableData only evaluates strings recognized as scripts.
        String value = ScriptProcessor.isScript(script) ? ScriptProcessor.computeValue(script, vars) : script;
        return value.replace('_', ' ');
    }
    @SuppressWarnings("unchecked")
    public static void main(String[] args) throws Exception {
        if (args.length != 2) throw new IllegalArgumentException("Usage: package-root fixture.xml");
        com.aof.feature.manager.FeatureManager.initializeEmpty("unused-minigame-probe");
        Field cacheField = I18nMessagesFactory.class.getDeclaredField("_cacheLocaleMessages");
        cacheField.setAccessible(true);
        Map<String,HashMap<String,String>> cache = (Map<String,HashMap<String,String>>)cacheField.get(null);
        Method prefixMethod = I18nMessagesFactory.class.getDeclaredMethod("getCampaignObjectI18nPrefix", String.class);
        prefixMethod.setAccessible(true);
        for (String locale : List.of("en", "zh")) {
            Properties p = new Properties();
            try (InputStream in = Files.newInputStream(Path.of(args[0], "com/aof/resource/text/i18n/minigames-"+locale+".properties"))) {
                p.load(in);
            }
            String prefix = (String)prefixMethod.invoke(null, p.getProperty("CAMPAIGN"));
            if (!prefix.equals("aofzhminigames.")) throw new AssertionError(prefix);
            HashMap<String,String> values = new HashMap<>();
            for (String key : p.stringPropertyNames()) {
                if (!Set.of("CAMPAIGN", "LOCALE").contains(key)) values.put(prefix+key, p.getProperty(key));
            }
            cache.put(locale, values);
        }
        // An untranslated third locale must use the same English fallback.
        cache.put("de", new HashMap<>());
        localeField = I18nMessagesFactory.class.getDeclaredField("currentLocale");
        localeField.setAccessible(true);
        I18nMessagesFactory.raiseErrorOnWrongMessage = true;
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        Document document = factory.newDocumentBuilder().parse(new File(args[1]));
        NodeList cases = document.getElementsByTagName("case");
        for (int i = 0; i < cases.getLength(); i++) {
            Element c = (Element)cases.item(i);
            Map<String,String> en = new HashMap<>(), zh = new HashMap<>();
            NodeList vars = c.getElementsByTagName("var");
            for (int j = 0; j < vars.getLength(); j++) {
                Element v = (Element)vars.item(j);
                en.put(v.getAttribute("name"), v.getAttribute("en"));
                zh.put(v.getAttribute("name"), v.getAttribute("zh"));
            }
            String original = evaluate("en", c.getAttribute("before"), en);
            for (String locale : List.of("en", "de", "zh")) {
                Map<String,String> variables = new HashMap<>(locale.equals("zh") ? zh : en);
                NodeList initializers = c.getElementsByTagName("init");
                for (int j = 0; j < initializers.getLength(); j++) {
                    Element init = (Element)initializers.item(j);
                    variables.put(init.getAttribute("name"), evaluate(locale, init.getAttribute("script"), variables));
                }
                String actual = evaluate(locale, c.getAttribute("after"), variables);
                String expected = locale.equals("zh") ? c.getAttribute("expected") : original;
                if (!actual.equals(expected)) throw new AssertionError("Case " + i + " / " + locale
                    + ": expected [" + expected + "] got [" + actual + "] for " + c.getAttribute("after"));
            }
        }
        System.out.println("PASS: " + cases.getLength() + " display cases in zh/en/de using the actual ScriptProcessor.");
        System.out.println("PASS: English and third-locale fallback exactly match original expressions; Chinese results match expected text.");
        System.out.println("NOTE: In-memory localization only; Workshop precedence, gameplay UI and save/resume not tested.");
    }
}
