"""Words shown on Screen 01, in five languages.

The language code is saved in session state. get_copy() returns the
matching sentences. Proper names and the number 108 stay as they are.
"""

from __future__ import annotations

# code, label on the pill, flag
LANGUAGES: list[tuple[str, str, str]] = [
    ("en", "English", "🇺🇸"),
    ("te", "తెలుగు (Telugu)", "🇮🇳"),
    ("hi", "हिन्दी (Hindi)", "🇮🇳"),
    ("ta", "தமிழ் (Tamil)", "🇮🇳"),
    ("kn", "ಕನ್ನಡ (Kannada)", "🇮🇳"),
]

TEXT: dict[str, dict[str, str]] = {
    "en": {
        "tagline": "AI HEALTHCARE INTELLIGENCE | ANY TIME CLINIC • HEALTH ATM",
        "site": "Site: Hyderabad • Oxygen Homes",
        "kiosk": "Kiosk ID: ATC-HYD-01",
        "audio_label": "Audio Prompts",
        "audio_on": "ON",
        "audio_off": "OFF",
        "operator_help": "Operator Help",
        "font_down_help": "Make all text smaller",
        "font_up_help": "Make all text larger",
        "speech": "Welcome to Your AI Health Assistant!\nLet's begin your guided checkup today.",
        "get_started": "GET STARTED",
        "welcome_title": "Welcome to VINEXA™",
        "welcome_subtitle": "AI Healthcare Intelligence Platform for Any Time Clinic",
        "welcome_points": "Guided Symptom Intake • Vitals Screening • Doctor Consultation Support",
        "language_heading": "SELECT YOUR PREFERRED LANGUAGE",
        "start": "START CHECKUP",
        "time_note": "Takes approximately 10–12 minutes • No medical history required to start",
        "privacy_title": "Privacy Secured:",
        "privacy_body": "DPDP Act Compliant • Data Encrypted",
        "rmp_note": "Note: All medical evaluations require Registered Medical Practitioner (RMP) review",
        "emergency_line": "For medical emergencies, please press Emergency Help or call 108 immediately",
        "emergency_button": "Emergency Assistance",
        "close": "Close",
        "back": "Back to welcome",
        "placeholder_title": "Screen 02 is not built yet",
        "placeholder_body": "This is a temporary stop. The next checkup screen will be added only after you approve it. Your language, text size, and audio choice are still saved.",
        "avatar_alt": "Illustrated AI doctor in a white coat with a stethoscope",
        "groq_title": "Groq key",
    },
    "te": {
        "tagline": "AI ఆరోగ్య సమాచారం | ఎనీ టైమ్ క్లినిక్ • హెల్త్ ATM",
        "site": "స్థలం: హైదరాబాద్ • ఆక్సిజన్ హోమ్స్",
        "kiosk": "కియోస్క్ ఐడి: ATC-HYD-01",
        "audio_label": "ఆడియో సూచనలు",
        "audio_on": "ఆన్",
        "audio_off": "ఆఫ్",
        "operator_help": "ఆపరేటర్ సహాయం",
        "font_down_help": "అన్ని అక్షరాలను చిన్నవిగా చేయండి",
        "font_up_help": "అన్ని అక్షరాలను పెద్దవిగా చేయండి",
        "speech": "మీ AI ఆరోగ్య సహాయకుడికి స్వాగతం!\nఈరోజు మీ మార్గదర్శక తనిఖీని ప్రారంభిద్దాం.",
        "get_started": "ప్రారంభించండి",
        "welcome_title": "VINEXA™కి స్వాగతం",
        "welcome_subtitle": "ఎనీ టైమ్ క్లినిక్ కోసం AI ఆరోగ్య సమాచార వేదిక",
        "welcome_points": "మార్గదర్శక లక్షణ సేకరణ • వైటల్స్ పరీక్ష • వైద్య సలహా మద్దతు",
        "language_heading": "మీకు ఇష్టమైన భాషను ఎంచుకోండి",
        "start": "తనిఖీ ప్రారంభించండి",
        "time_note": "సుమారు 10–12 నిమిషాలు పడుతుంది • ప్రారంభించడానికి వైద్య చరిత్ర అవసరం లేదు",
        "privacy_title": "గోప్యత సురక్షితం:",
        "privacy_body": "DPDP చట్టం ప్రకారం • డేటా ఎన్‌క్రిప్ట్ చేయబడింది",
        "rmp_note": "గమనిక: అన్ని వైద్య మూల్యాంకనాలకు నమోదిత వైద్య అభ్యాసకుడి (RMP) సమీక్ష అవసరం",
        "emergency_line": "వైద్య అత్యవసరాలకు, దయచేసి అత్యవసర సహాయం నొక్కండి లేదా వెంటనే 108కి కాల్ చేయండి",
        "emergency_button": "అత్యవసర సహాయం",
        "close": "మూసివేయండి",
        "back": "స్వాగతానికి వెనక్కి",
        "placeholder_title": "స్క్రీన్ 02 ఇంకా తయారు కాలేదు",
        "placeholder_body": "ఇది తాత్కాలిక ఆగు. తదుపరి తనిఖీ స్క్రీన్ మీరు ఆమోదించిన తర్వాతే చేర్చబడుతుంది. మీ భాష, అక్షర పరిమాణం మరియు ఆడియో ఎంపిక ఇంకా భద్రంగా ఉన్నాయి.",
        "avatar_alt": "తెల్ల కోటు మరియు స్టెతస్కోప్‌తో ఉన్న AI వైద్యుడి చిత్రం",
        "groq_title": "Groq కీ",
    },
    "hi": {
        "tagline": "AI स्वास्थ्य बुद्धिमत्ता | एनी टाइम क्लिनिक • हेल्थ ATM",
        "site": "स्थान: हैदराबाद • ऑक्सीजन होम्स",
        "kiosk": "कियोस्क आईडी: ATC-HYD-01",
        "audio_label": "ऑडियो संकेत",
        "audio_on": "चालू",
        "audio_off": "बंद",
        "operator_help": "ऑपरेटर सहायता",
        "font_down_help": "सारा पाठ छोटा करें",
        "font_up_help": "सारा पाठ बड़ा करें",
        "speech": "आपके AI स्वास्थ्य सहायक में आपका स्वागत है!\nआज अपनी मार्गदर्शित जाँच शुरू करते हैं।",
        "get_started": "शुरू करें",
        "welcome_title": "VINEXA™ में आपका स्वागत है",
        "welcome_subtitle": "एनी टाइम क्लिनिक के लिए AI स्वास्थ्य बुद्धिमत्ता मंच",
        "welcome_points": "मार्गदर्शित लक्षण संग्रह • वाइटल्स जाँच • डॉक्टर परामर्श सहायता",
        "language_heading": "अपनी पसंदीदा भाषा चुनें",
        "start": "जाँच शुरू करें",
        "time_note": "लगभग 10–12 मिनट लगते हैं • शुरू करने के लिए चिकित्सा इतिहास जरूरी नहीं",
        "privacy_title": "गोपनीयता सुरक्षित:",
        "privacy_body": "DPDP अधिनियम के अनुरूप • डेटा एन्क्रिप्टेड",
        "rmp_note": "नोट: सभी चिकित्सा मूल्यांकनों के लिए पंजीकृत चिकित्सक (RMP) की समीक्षा आवश्यक है",
        "emergency_line": "चिकित्सा आपात स्थिति में आपातकालीन सहायता दबाएँ या तुरंत 108 पर कॉल करें",
        "emergency_button": "आपातकालीन सहायता",
        "close": "बंद करें",
        "back": "स्वागत पर वापस",
        "placeholder_title": "स्क्रीन 02 अभी नहीं बनी है",
        "placeholder_body": "यह एक अस्थायी पड़ाव है। अगली जाँच स्क्रीन आपके अनुमोदन के बाद ही जोड़ी जाएगी। आपकी भाषा, अक्षर आकार और ऑडियो विकल्प सहेजे हुए हैं।",
        "avatar_alt": "सफेद कोट और स्टेथोस्कोप में AI डॉक्टर का चित्र",
        "groq_title": "Groq कुंजी",
    },
    "ta": {
        "tagline": "AI சுகாதார நுண்ணறிவு | எனி டைம் கிளினிக் • ஹெல்த் ATM",
        "site": "இடம்: ஹைதராபாத் • ஆக்சிஜன் ஹோம்ஸ்",
        "kiosk": "கியாஸ்க் ஐடி: ATC-HYD-01",
        "audio_label": "ஒலி அறிவுறுத்தல்கள்",
        "audio_on": "இயக்கு",
        "audio_off": "நிறுத்து",
        "operator_help": "இயக்குநர் உதவி",
        "font_down_help": "எல்லா எழுத்தையும் சிறியதாக்கு",
        "font_up_help": "எல்லா எழுத்தையும் பெரிதாக்கு",
        "speech": "உங்கள் AI சுகாதார உதவியாளருக்கு வரவேற்பு!\nஇன்று உங்கள் வழிகாட்டப்பட்ட பரிசோதனையைத் தொடங்குவோம்.",
        "get_started": "தொடங்குங்கள்",
        "welcome_title": "VINEXA™-க்கு வரவேற்பு",
        "welcome_subtitle": "எனி டைம் கிளினிக்கிற்கான AI சுகாதார நுண்ணறிவு தளம்",
        "welcome_points": "வழிகாட்டப்பட்ட அறிகுறி சேகரிப்பு • உயிர் அறிகுறி பரிசோதனை • மருத்துவர் ஆலோசனை ஆதரவு",
        "language_heading": "விருப்பமான மொழியைத் தேர்ந்தெடுக்கவும்",
        "start": "பரிசோதனையைத் தொடங்கு",
        "time_note": "சுமார் 10–12 நிமிடங்கள் ஆகும் • தொடங்க மருத்துவ வரலாறு தேவையில்லை",
        "privacy_title": "தனியுரிமை பாதுகாக்கப்பட்டது:",
        "privacy_body": "DPDP சட்டத்தின்படி • தரவு மறைகுறியாக்கப்பட்டது",
        "rmp_note": "குறிப்பு: அனைத்து மருத்துவ மதிப்பீடுகளுக்கும் பதிவுசெய்யப்பட்ட மருத்துவர் (RMP) ஆய்வு தேவை",
        "emergency_line": "மருத்துவ அவசரங்களுக்கு, அவசர உதவியை அழுத்தவும் அல்லது உடனே 108-ஐ அழைக்கவும்",
        "emergency_button": "அவசர உதவி",
        "close": "மூடு",
        "back": "வரவேற்புக்குத் திரும்பு",
        "placeholder_title": "திரை 02 இன்னும் உருவாக்கப்படவில்லை",
        "placeholder_body": "இது ஒரு தற்காலிக நிறுத்தம். அடுத்த பரிசோதனைத் திரை நீங்கள் ஒப்புதல் அளித்த பிறகே சேர்க்கப்படும். உங்கள் மொழி, எழுத்து அளவு மற்றும் ஒலி தேர்வு சேமிக்கப்பட்டுள்ளன.",
        "avatar_alt": "வெள்ளை அங்கி மற்றும் ஸ்டெத்தஸ்கோப்புடன் AI மருத்துவர் படம்",
        "groq_title": "Groq திறவுகோல்",
    },
    "kn": {
        "tagline": "AI ಆರೋಗ್ಯ ಬುದ್ಧಿಮತ್ತೆ | ಎನಿ ಟೈಮ್ ಕ್ಲಿನಿಕ್ • ಹೆಲ್ತ್ ATM",
        "site": "ಸ್ಥಳ: ಹೈದರಾಬಾದ್ • ಆಕ್ಸಿಜನ್ ಹೋಮ್ಸ್",
        "kiosk": "ಕಿಯೋಸ್ಕ್ ಐಡಿ: ATC-HYD-01",
        "audio_label": "ಆಡಿಯೊ ಸೂಚನೆಗಳು",
        "audio_on": "ಆನ್",
        "audio_off": "ಆಫ್",
        "operator_help": "ಆಪರೇಟರ್ ಸಹಾಯ",
        "font_down_help": "ಎಲ್ಲಾ ಅಕ್ಷರಗಳನ್ನು ಚಿಕ್ಕದಾಗಿಸಿ",
        "font_up_help": "ಎಲ್ಲಾ ಅಕ್ಷರಗಳನ್ನು ದೊಡ್ಡದಾಗಿಸಿ",
        "speech": "ನಿಮ್ಮ AI ಆರೋಗ್ಯ ಸಹಾಯಕರಿಗೆ ಸ್ವಾಗತ!\nಇಂದು ನಿಮ್ಮ ಮಾರ್ಗದರ್ಶಿತ ತಪಾಸಣೆಯನ್ನು ಆರಂಭಿಸೋಣ.",
        "get_started": "ಪ್ರಾರಂಭಿಸಿ",
        "welcome_title": "VINEXA™ ಗೆ ಸ್ವಾಗತ",
        "welcome_subtitle": "ಎನಿ ಟೈಮ್ ಕ್ಲಿನಿಕ್‌ಗಾಗಿ AI ಆರೋಗ್ಯ ಬುದ್ಧಿಮತ್ತೆ ವೇದಿಕೆ",
        "welcome_points": "ಮಾರ್ಗದರ್ಶಿತ ಲಕ್ಷಣ ಸಂಗ್ರಹ • ವೈಟಲ್ಸ್ ಪರೀಕ್ಷೆ • ವೈದ್ಯರ ಸಮಾಲೋಚನೆ ಬೆಂಬಲ",
        "language_heading": "ನಿಮ್ಮ ಆದ್ಯತೆಯ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "start": "ತಪಾಸಣೆ ಪ್ರಾರಂಭಿಸಿ",
        "time_note": "ಸುಮಾರು 10–12 ನಿಮಿಷ ಬೇಕಾಗುತ್ತದೆ • ಪ್ರಾರಂಭಿಸಲು ವೈದ್ಯಕೀಯ ಇತಿಹಾಸ ಅಗತ್ಯವಿಲ್ಲ",
        "privacy_title": "ಗೌಪ್ಯತೆ ಸುರಕ್ಷಿತ:",
        "privacy_body": "DPDP ಕಾಯ್ದೆ ಅನುಸಾರ • ಡೇಟಾ ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗಿದೆ",
        "rmp_note": "ಸೂಚನೆ: ಎಲ್ಲಾ ವೈದ್ಯಕೀಯ ಮೌಲ್ಯಮಾಪನಗಳಿಗೆ ನೋಂದಾಯಿತ ವೈದ್ಯರ (RMP) ಪರಿಶೀಲನೆ ಅಗತ್ಯ",
        "emergency_line": "ವೈದ್ಯಕೀಯ ತುರ್ತು ಸಂದರ್ಭದಲ್ಲಿ ತುರ್ತು ಸಹಾಯ ಒತ್ತಿ ಅಥವಾ ತಕ್ಷಣ 108ಗೆ ಕರೆ ಮಾಡಿ",
        "emergency_button": "ತುರ್ತು ಸಹಾಯ",
        "close": "ಮುಚ್ಚಿ",
        "back": "ಸ್ವಾಗತಕ್ಕೆ ಹಿಂದಿರುಗಿ",
        "placeholder_title": "ಪರದೆ 02 ಇನ್ನೂ ನಿರ್ಮಿಸಿಲ್ಲ",
        "placeholder_body": "ಇದು ತಾತ್ಕಾಲಿಕ ನಿಲುಗಡೆ. ಮುಂದಿನ ತಪಾಸಣೆ ಪರದೆಯನ್ನು ನೀವು ಅನುಮೋದಿಸಿದ ನಂತರವೇ ಸೇರಿಸಲಾಗುತ್ತದೆ. ನಿಮ್ಮ ಭಾಷೆ, ಅಕ್ಷರ ಗಾತ್ರ ಮತ್ತು ಆಡಿಯೊ ಆಯ್ಕೆ ಉಳಿದಿವೆ.",
        "avatar_alt": "ಬಿಳಿ ಕೋಟು ಮತ್ತು ಸ್ಟೆತಸ್ಕೋಪ್ ಧರಿಸಿದ AI ವೈದ್ಯರ ಚಿತ್ರ",
        "groq_title": "Groq ಕೀ",
    },
}

HELP: dict[str, list[str]] = {
    "en": [
        "You are on kiosk ATC-HYD-01 at Oxygen Homes, Hyderabad.",
        "A− makes all text smaller. A+ makes all text larger.",
        "Audio Prompts only remembers ON or OFF. This screen does not play sound yet.",
        "Choose a language, then press START CHECKUP.",
        "The next screen is not built yet.",
        "For a medical emergency, call 108. This kiosk does not give emergency treatment.",
    ],
    "te": [
        "మీరు హైదరాబాద్‌లోని ఆక్సిజన్ హోమ్స్‌లో కియోస్క్ ATC-HYD-01 వద్ద ఉన్నారు.",
        "A− అన్ని అక్షరాలను చిన్నవిగా చేస్తుంది. A+ అన్ని అక్షరాలను పెద్దవిగా చేస్తుంది.",
        "ఆడియో సూచనలు ఆన్ లేదా ఆఫ్‌ను మాత్రమే గుర్తుంచుకుంటాయి. ఈ స్క్రీన్ ఇంకా శబ్దం వినిపించదు.",
        "భాషను ఎంచుకుని, తనిఖీ ప్రారంభించండి నొక్కండి.",
        "తదుపరి స్క్రీన్ ఇంకా తయారు కాలేదు.",
        "వైద్య అత్యవసరానికి 108కి కాల్ చేయండి. ఈ కియోస్క్ అత్యవసర చికిత్స ఇవ్వదు.",
    ],
    "hi": [
        "आप हैदराबाद के ऑक्सीजन होम्स में कियोस्क ATC-HYD-01 पर हैं।",
        "A− सारा पाठ छोटा करता है। A+ सारा पाठ बड़ा करता है।",
        "ऑडियो संकेत केवल चालू या बंद याद रखता है। यह स्क्रीन अभी ध्वनि नहीं बजाती।",
        "भाषा चुनें, फिर जाँच शुरू करें दबाएँ।",
        "अगली स्क्रीन अभी नहीं बनी है।",
        "चिकित्सा आपात स्थिति में 108 पर कॉल करें। यह कियोस्क आपात उपचार नहीं देता।",
    ],
    "ta": [
        "நீங்கள் ஹைதராபாத்தில் உள்ள ஆக்சிஜன் ஹோம்ஸில் கியாஸ்க் ATC-HYD-01-ல் இருக்கிறீர்கள்.",
        "A− எல்லா எழுத்தையும் சிறியதாக்கும். A+ எல்லா எழுத்தையும் பெரிதாக்கும்.",
        "ஒலி அறிவுறுத்தல்கள் இயக்கு அல்லது நிறுத்து என்பதையே நினைவில் வைக்கும். இந்தத் திரை இன்னும் ஒலி இயக்காது.",
        "மொழியைத் தேர்ந்தெடுத்து, பரிசோதனையைத் தொடங்கு என்பதை அழுத்தவும்.",
        "அடுத்த திரை இன்னும் உருவாக்கப்படவில்லை.",
        "மருத்துவ அவசரத்திற்கு 108-ஐ அழைக்கவும். இந்தக் கியாஸ்க் அவசர சிகிச்சை அளிக்காது.",
    ],
    "kn": [
        "ನೀವು ಹೈದರಾಬಾದ್‌ನ ಆಕ್ಸಿಜನ್ ಹೋಮ್ಸ್‌ನಲ್ಲಿ ಕಿಯೋಸ್ಕ್ ATC-HYD-01 ನಲ್ಲಿದ್ದೀರಿ.",
        "A− ಎಲ್ಲಾ ಅಕ್ಷರಗಳನ್ನು ಚಿಕ್ಕದಾಗಿಸುತ್ತದೆ. A+ ಎಲ್ಲಾ ಅಕ್ಷರಗಳನ್ನು ದೊಡ್ಡದಾಗಿಸುತ್ತದೆ.",
        "ಆಡಿಯೊ ಸೂಚನೆಗಳು ಆನ್ ಅಥವಾ ಆಫ್ ಅನ್ನು ಮಾತ್ರ ನೆನಪಿಡುತ್ತವೆ. ಈ ಪರದೆ ಇನ್ನೂ ಧ್ವನಿ ನುಡಿಸುವುದಿಲ್ಲ.",
        "ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ತಪಾಸಣೆ ಪ್ರಾರಂಭಿಸಿ ಒತ್ತಿ.",
        "ಮುಂದಿನ ಪರದೆ ಇನ್ನೂ ನಿರ್ಮಿಸಿಲ್ಲ.",
        "ವೈದ್ಯಕೀಯ ತುರ್ತು ಸಂದರ್ಭದಲ್ಲಿ 108ಗೆ ಕರೆ ಮಾಡಿ. ಈ ಕಿಯೋಸ್ಕ್ ತುರ್ತು ಚಿಕಿತ್ಸೆ ನೀಡುವುದಿಲ್ಲ.",
    ],
}

EMERGENCY: dict[str, list[str]] = {
    "en": [
        "Call 108 immediately.",
        "This kiosk cannot treat an emergency.",
        "Do not wait for a checkup screen. Use a phone and call 108.",
        "A staff member at Oxygen Homes, Hyderabad can help you reach a phone.",
    ],
    "te": [
        "వెంటనే 108కి కాల్ చేయండి.",
        "ఈ కియోస్క్ అత్యవసర చికిత్స ఇవ్వదు.",
        "తనిఖీ స్క్రీన్ కోసం వేచి ఉండకండి. ఫోన్ ఉపయోగించి 108కి కాల్ చేయండి.",
        "హైదరాబాద్‌లోని ఆక్సిజన్ హోమ్స్ సిబ్బంది ఫోన్ చేరుకోవడంలో సహాయం చేస్తారు.",
    ],
    "hi": [
        "तुरंत 108 पर कॉल करें।",
        "यह कियोस्क आपात उपचार नहीं कर सकता।",
        "जाँच स्क्रीन का इंतज़ार न करें। फोन से 108 पर कॉल करें।",
        "हैदराबाद के ऑक्सीजन होम्स का कर्मचारी फोन तक पहुँचने में मदद कर सकता है।",
    ],
    "ta": [
        "உடனே 108-ஐ அழைக்கவும்.",
        "இந்தக் கியாஸ்க் அவசர சிகிச்சை அளிக்காது.",
        "பரிசோதனைத் திரைக்காக காத்திருக்க வேண்டாம். தொலைபேசியில் 108-ஐ அழைக்கவும்.",
        "ஹைதராபாத் ஆக்சிஜன் ஹோம்ஸ் ஊழியர் தொலைபேசியை அடைய உதவுவார்.",
    ],
    "kn": [
        "ತಕ್ಷಣ 108ಗೆ ಕರೆ ಮಾಡಿ.",
        "ಈ ಕಿಯೋಸ್ಕ್ ತುರ್ತು ಚಿಕಿತ್ಸೆ ನೀಡಲು ಸಾಧ್ಯವಿಲ್ಲ.",
        "ತಪಾಸಣೆ ಪರದೆಗಾಗಿ ಕಾಯಬೇಡಿ. ಫೋನ್‌ನಿಂದ 108ಗೆ ಕರೆ ಮಾಡಿ.",
        "ಹೈದರಾಬಾದ್ ಆಕ್ಸಿಜನ್ ಹೋಮ್ಸ್ ಸಿಬ್ಬಂದಿ ಫೋನ್ ತಲುಪಲು ಸಹಾಯ ಮಾಡಬಹುದು.",
    ],
}


CONSENT: dict[str, dict[str, str | list[str]]] = {
    "en": {
        "consent_intro": "Please review our data protection practices and provide your consent to begin your health check.",
        "consent_card_title": "Plain-Language Privacy Notice",
        "consent_card_subtitle": "How we protect and use your information (DPDP Act 2023)",
        "consent_points": [
            "Why we collect it: to guide this checkup and prepare information for a Registered Medical Practitioner (RMP).",
            "What is needed: symptoms you report and vital measurements for this visit. A rash photo is included only if you give separate permission.",
            "Protection: health information for this checkup is encrypted. It is not shared for commercial use.",
            "RMP review: clinical evaluation and medical decisions require review by a Registered Medical Practitioner (RMP).",
            "Photography: rash photography is optional and needs its own permission. The camera stays off unless you authorize it.",
            "Session reset: information kept for this kiosk visit is cleared when the session is completed, times out, or is cancelled.",
            "Your choice: you can withhold consent, or withdraw it before the checkup is completed.",
        ],
        "consent_auth_heading": "Explicit consent and authorizations",
        "consent_required_label": "Clinical data processing consent (required). I understand this notice and consent to processing the symptoms I report and the vital measurements from this checkup for RMP review.",
        "consent_photo_label": "Clinical rash and skin photography consent (optional). I explicitly authorize a close-up photo for RMP review. If I leave this unselected, the camera stays off.",
        "consent_notice": "VINEXA supports care navigation. It does not replace a qualified doctor. For a medical emergency, call 108.",
        "consent_status_title": "Consent status",
        "status_need": "Mandatory consent is required before you can continue.",
        "status_no_photo": "Privacy consent is recorded for this visit. Rash photography is not authorized. The camera stays off.",
        "status_photo": "Privacy consent is recorded for this visit. Rash photography is authorized for a later step. The camera is not turned on here.",
        "consent_back": "Back",
        "consent_continue": "Agree and Continue",
        "screen3_title": "Screen 03 is not built yet",
        "screen3_body": "Your consent choice is saved only for this visit. The next screen will be added after you approve it.",
        "screen3_back": "Back to consent",
    },
    "te": {
        "consent_intro": "మీ ఆరోగ్య తనిఖీ ప్రారంభించే ముందు డేటా రక్షణ వివరాలను చదివి మీ సమ్మతిని ఇవ్వండి.",
        "consent_card_title": "సరళమైన గోప్యతా నోటీసు",
        "consent_card_subtitle": "మీ సమాచారాన్ని మేము ఎలా ఉపయోగిస్తాము (DPDP చట్టం 2023)",
        "consent_points": [
            "ఎందుకు: ఈ తనిఖీకి మార్గదర్శనం ఇవ్వడానికి మరియు నమోదిత వైద్య అభ్యాసకుడి (RMP) సమీక్షకు సమాచారం సిద్ధం చేయడానికి.",
            "ఏమి కావాలి: మీరు చెప్పే లక్షణాలు మరియు ఈ సందర్శన వైటల్స్. దద్దురు ఫోటో మీరు వేరే అనుమతి ఇస్తేనే చేర్చబడుతుంది.",
            "రక్షణ: ఈ తనిఖీ ఆరోగ్య సమాచారం ఎన్‌క్రిప్ట్ చేయబడుతుంది. వాణిజ్య వినియోగానికి పంచబడదు.",
            "RMP సమీక్ష: వైద్య మూల్యాంకనం మరియు వైద్య నిర్ణయాలకు RMP సమీక్ష అవసరం.",
            "ఫోటోగ్రఫీ: దద్దురు ఫోటో ఐచ్ఛికం. దానికి వేరే అనుమతి కావాలి. మీరు అనుమతించకపోతే కెమెరా ఆఫ్‌లోనే ఉంటుంది.",
            "సెషన్ ముగింపు: ఈ కియోస్క్ సందర్శన సమాచారం సెషన్ పూర్తి, గడువు ముగింపు లేదా రద్దు అయినప్పుడు తొలగించబడుతుంది.",
            "మీ ఎంపిక: మీరు సమ్మతి ఇవ్వకపోవచ్చు లేదా తనిఖీ పూర్తికాకముందే ఉపసంహరించవచ్చు.",
        ],
        "consent_auth_heading": "స్పష్టమైన సమ్మతి మరియు అనుమతులు",
        "consent_required_label": "వైద్య డేటా ప్రాసెసింగ్ సమ్మతి (తప్పనిసరి). నేను ఈ నోటీసు అర్థం చేసుకున్నాను. నేను చెప్పే లక్షణాలు మరియు ఈ తనిఖీ వైటల్స్‌ను RMP సమీక్ష కోసం ప్రాసెస్ చేయడానికి సమ్మతిస్తున్నాను.",
        "consent_photo_label": "దద్దురు మరియు చర్మ ఫోటో సమ్మతి (ఐచ్ఛికం). RMP సమీక్ష కోసం క్లోజప్ ఫోటోకు నేను స్పష్టంగా అనుమతిస్తున్నాను. దీన్ని ఎంచుకోకపోతే కెమెరా ఆఫ్‌లోనే ఉంటుంది.",
        "consent_notice": "VINEXA సంరక్షణ మార్గదర్శనానికి తోడ్పడుతుంది. ఇది అర్హత కలిగిన వైద్యుడి స్థానం కాదు. వైద్య అత్యవసరానికి 108కి కాల్ చేయండి.",
        "consent_status_title": "సమ్మతి స్థితి",
        "status_need": "కొనసాగడానికి తప్పనిసరి సమ్మతి అవసరం.",
        "status_no_photo": "ఈ సందర్శనకు గోప్యతా సమ్మతి నమోదైంది. దద్దురు ఫోటో అనుమతి లేదు. కెమెరా ఆఫ్‌లో ఉంది.",
        "status_photo": "ఈ సందర్శనకు గోప్యతా సమ్మతి నమోదైంది. దద్దురు ఫోటో తర్వాతి దశకు అనుమతించబడింది. ఈ స్క్రీన్‌లో కెమెరా ఆన్ కాదు.",
        "consent_back": "వెనక్కి",
        "consent_continue": "అంగీకరించి కొనసాగండి",
        "screen3_title": "స్క్రీన్ 03 ఇంకా తయారు కాలేదు",
        "screen3_body": "మీ సమ్మతి ఈ సందర్శనకు మాత్రమే భద్రంగా ఉంది. తదుపరి స్క్రీన్ మీరు ఆమోదించిన తర్వాత చేర్చబడుతుంది.",
        "screen3_back": "సమ్మతికి వెనక్కి",
    },
    "hi": {
        "consent_intro": "अपनी स्वास्थ्य जाँच शुरू करने से पहले डेटा सुरक्षा जानकारी पढ़ें और अपनी सहमति दें।",
        "consent_card_title": "सरल गोपनीयता सूचना",
        "consent_card_subtitle": "हम आपकी जानकारी कैसे सुरक्षित रखते और उपयोग करते हैं (DPDP अधिनियम 2023)",
        "consent_points": [
            "क्यों: इस जाँच का मार्गदर्शन करने और पंजीकृत चिकित्सक (RMP) की समीक्षा के लिए जानकारी तैयार करने हेतु।",
            "क्या आवश्यक है: आपके बताए लक्षण और इस मुलाकात के वाइटल्स। चकत्ते की फोटो केवल अलग अनुमति पर शामिल होती है।",
            "सुरक्षा: इस जाँच की स्वास्थ्य जानकारी एन्क्रिप्ट की जाती है। इसे व्यावसायिक उपयोग के लिए साझा नहीं किया जाता।",
            "RMP समीक्षा: चिकित्सीय मूल्यांकन और चिकित्सा निर्णयों के लिए RMP की समीक्षा आवश्यक है।",
            "फोटोग्राफी: चकत्ते की फोटो वैकल्पिक है और इसके लिए अलग अनुमति चाहिए। अनुमति न होने पर कैमरा बंद रहता है।",
            "सत्र समाप्ति: इस कियोस्क मुलाकात की जानकारी सत्र पूरा होने, समय समाप्त होने या रद्द होने पर मिटा दी जाती है।",
            "आपकी पसंद: आप सहमति रोक सकते हैं, या जाँच पूरी होने से पहले वापस ले सकते हैं।",
        ],
        "consent_auth_heading": "स्पष्ट सहमति और अनुमतियाँ",
        "consent_required_label": "नैदानिक डेटा प्रोसेसिंग सहमति (अनिवार्य)। मैंने यह सूचना समझ ली है। मैं अपने बताए लक्षणों और इस जाँच के वाइटल्स को RMP समीक्षा के लिए प्रोसेस करने की सहमति देता/देती हूँ।",
        "consent_photo_label": "चकत्ते और त्वचा की फोटो सहमति (वैकल्पिक)। मैं RMP समीक्षा के लिए क्लोज़-अप फोटो की स्पष्ट अनुमति देता/देती हूँ। इसे न चुनने पर कैमरा बंद रहता है।",
        "consent_notice": "VINEXA देखभाल मार्गदर्शन में सहायता करता है। यह योग्य डॉक्टर का स्थान नहीं लेता। चिकित्सा आपात स्थिति में 108 पर कॉल करें।",
        "consent_status_title": "सहमति स्थिति",
        "status_need": "आगे बढ़ने से पहले अनिवार्य सहमति आवश्यक है।",
        "status_no_photo": "इस मुलाकात के लिए गोपनीयता सहमति दर्ज है। चकत्ते की फोटो की अनुमति नहीं है। कैमरा बंद है।",
        "status_photo": "इस मुलाकात के लिए गोपनीयता सहमति दर्ज है। चकत्ते की फोटो बाद के चरण के लिए अधिकृत है। इस स्क्रीन पर कैमरा चालू नहीं होता।",
        "consent_back": "वापस",
        "consent_continue": "सहमत होकर आगे बढ़ें",
        "screen3_title": "स्क्रीन 03 अभी नहीं बनी है",
        "screen3_body": "आपकी सहमति केवल इस मुलाकात के लिए सहेजी गई है। अगली स्क्रीन आपके अनुमोदन के बाद जोड़ी जाएगी।",
        "screen3_back": "सहमति पर वापस",
    },
    "ta": {
        "consent_intro": "உங்கள் சுகாதார பரிசோதனையைத் தொடங்கும் முன் தரவு பாதுகாப்பு விவரங்களைப் படித்து உங்கள் ஒப்புதலை அளியுங்கள்.",
        "consent_card_title": "எளிய தனியுரிமை அறிவிப்பு",
        "consent_card_subtitle": "உங்கள் தகவலை நாங்கள் எப்படிப் பாதுகாத்துப் பயன்படுத்துகிறோம் (DPDP சட்டம் 2023)",
        "consent_points": [
            "ஏன்: இந்தப் பரிசோதனைக்கு வழிகாட்டவும், பதிவுசெய்யப்பட்ட மருத்துவர் (RMP) ஆய்வுக்குத் தகவல் தயாரிக்கவும்.",
            "என்ன தேவை: நீங்கள் கூறும் அறிகுறிகளும் இந்த வருகையின் உயிர் அறிகுறிகளும். தடிப்பு புகைப்படம் தனி அனுமதி இருந்தால் மட்டுமே சேர்க்கப்படும்.",
            "பாதுகாப்பு: இந்தப் பரிசோதனையின் சுகாதாரத் தகவல் மறைகுறியாக்கப்படும். வணிகப் பயன்பாட்டுக்குப் பகிரப்படாது.",
            "RMP ஆய்வு: மருத்துவ மதிப்பீடு மற்றும் மருத்துவ முடிவுகளுக்கு RMP ஆய்வு தேவை.",
            "புகைப்படம்: தடிப்பு புகைப்படம் விருப்பத் தேர்வு. அதற்குத் தனி அனுமதி வேண்டும். அனுமதி இல்லையென்றால் கேமரா அணைந்தே இருக்கும்.",
            "அமர்வு முடிவு: இந்தக் கியாஸ்க் வருகையின் தகவல் அமர்வு முடிவு, நேர முடிவு அல்லது ரத்து ஆகும்போது அழிக்கப்படும்.",
            "உங்கள் தேர்வு: ஒப்புதலைத் தவிர்க்கலாம், அல்லது பரிசோதனை முடியும் முன் திரும்பப் பெறலாம்.",
        ],
        "consent_auth_heading": "தெளிவான ஒப்புதல் மற்றும் அனுமதிகள்",
        "consent_required_label": "மருத்துவத் தரவு செயலாக்க ஒப்புதல் (கட்டாயம்). இந்த அறிவிப்பைப் புரிந்துகொண்டேன். நான் கூறும் அறிகுறிகளையும் இந்தப் பரிசோதனையின் உயிர் அறிகுறிகளையும் RMP ஆய்வுக்காகச் செயலாக்க ஒப்புகிறேன்.",
        "consent_photo_label": "தடிப்பு மற்றும் தோல் புகைப்பட ஒப்புதல் (விருப்பம்). RMP ஆய்வுக்கான நெருக்கப் படத்துக்குத் தெளிவாக அனுமதிக்கிறேன். இதைத் தேர்ந்தெடுக்காவிட்டால் கேமரா அணைந்தே இருக்கும்.",
        "consent_notice": "VINEXA பராமரிப்பு வழிகாட்டலுக்கு உதவுகிறது. இது தகுதியான மருத்துவருக்கு மாற்றாகாது. மருத்துவ அவசரத்திற்கு 108-ஐ அழைக்கவும்.",
        "consent_status_title": "ஒப்புதல் நிலை",
        "status_need": "தொடர கட்டாய ஒப்புதல் தேவை.",
        "status_no_photo": "இந்த வருகைக்கான தனியுரிமை ஒப்புதல் பதிவாகியது. தடிப்பு புகைப்பட அனுமதி இல்லை. கேமரா அணைந்துள்ளது.",
        "status_photo": "இந்த வருகைக்கான தனியுரிமை ஒப்புதல் பதிவாகியது. தடிப்பு புகைப்படம் அடுத்த படிக்கு அனுமதிக்கப்பட்டது. இந்தத் திரையில் கேமரா இயக்கப்படாது.",
        "consent_back": "பின்செல்",
        "consent_continue": "ஒப்புக்கொண்டு தொடரவும்",
        "screen3_title": "திரை 03 இன்னும் உருவாக்கப்படவில்லை",
        "screen3_body": "உங்கள் ஒப்புதல் இந்த வருகைக்கு மட்டுமே சேமிக்கப்பட்டுள்ளது. அடுத்த திரை நீங்கள் ஒப்புதல் அளித்த பிறகு சேர்க்கப்படும்.",
        "screen3_back": "ஒப்புதலுக்குத் திரும்பு",
    },
    "kn": {
        "consent_intro": "ನಿಮ್ಮ ಆರೋಗ್ಯ ತಪಾಸಣೆ ಆರಂಭಿಸುವ ಮೊದಲು ಡೇಟಾ ರಕ್ಷಣೆ ವಿವರಗಳನ್ನು ಓದಿ ನಿಮ್ಮ ಒಪ್ಪಿಗೆ ನೀಡಿ.",
        "consent_card_title": "ಸರಳ ಗೌಪ್ಯತಾ ಸೂಚನೆ",
        "consent_card_subtitle": "ನಿಮ್ಮ ಮಾಹಿತಿಯನ್ನು ನಾವು ಹೇಗೆ ರಕ್ಷಿಸಿ ಬಳಸುತ್ತೇವೆ (DPDP ಕಾಯ್ದೆ 2023)",
        "consent_points": [
            "ಏಕೆ: ಈ ತಪಾಸಣೆಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಲು ಮತ್ತು ನೋಂದಾಯಿತ ವೈದ್ಯರ (RMP) ಪರಿಶೀಲನೆಗೆ ಮಾಹಿತಿ ಸಿದ್ಧಪಡಿಸಲು.",
            "ಏನು ಬೇಕು: ನೀವು ಹೇಳುವ ಲಕ್ಷಣಗಳು ಮತ್ತು ಈ ಭೇಟಿಯ ವೈಟಲ್ಸ್. ದದ್ದು ಫೋಟೋ ನೀವು ಪ್ರತ್ಯೇಕ ಅನುಮತಿ ನೀಡಿದರೆ ಮಾತ್ರ ಸೇರುತ್ತದೆ.",
            "ರಕ್ಷಣೆ: ಈ ತಪಾಸಣೆಯ ಆರೋಗ್ಯ ಮಾಹಿತಿ ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗುತ್ತದೆ. ವಾಣಿಜ್ಯ ಬಳಕೆಗೆ ಹಂಚಲಾಗುವುದಿಲ್ಲ.",
            "RMP ಪರಿಶೀಲನೆ: ವೈದ್ಯಕೀಯ ಮೌಲ್ಯಮಾಪನ ಮತ್ತು ವೈದ್ಯಕೀಯ ನಿರ್ಧಾರಗಳಿಗೆ RMP ಪರಿಶೀಲನೆ ಅಗತ್ಯ.",
            "ಛಾಯಾಗ್ರಹಣ: ದದ್ದು ಫೋಟೋ ಐಚ್ಛಿಕ. ಅದಕ್ಕೆ ಪ್ರತ್ಯೇಕ ಅನುಮತಿ ಬೇಕು. ಅನುಮತಿ ಇಲ್ಲದಿದ್ದರೆ ಕ್ಯಾಮೆರಾ ಆಫ್ ಆಗಿರುತ್ತದೆ.",
            "ಸೆಷನ್ ಮುಕ್ತಾಯ: ಈ ಕಿಯೋಸ್ಕ್ ಭೇಟಿಯ ಮಾಹಿತಿ ಸೆಷನ್ ಪೂರ್ಣ, ಸಮಯ ಮುಕ್ತಾಯ ಅಥವಾ ರದ್ದಾದಾಗ ಅಳಿಸಲಾಗುತ್ತದೆ.",
            "ನಿಮ್ಮ ಆಯ್ಕೆ: ಒಪ್ಪಿಗೆ ನೀಡದಿರಬಹುದು ಅಥವಾ ತಪಾಸಣೆ ಪೂರ್ಣವಾಗುವ ಮೊದಲು ಹಿಂಪಡೆಯಬಹುದು.",
        ],
        "consent_auth_heading": "ಸ್ಪಷ್ಟ ಒಪ್ಪಿಗೆ ಮತ್ತು ಅನುಮತಿಗಳು",
        "consent_required_label": "ವೈದ್ಯಕೀಯ ಡೇಟಾ ಸಂಸ್ಕರಣಾ ಒಪ್ಪಿಗೆ (ಕಡ್ಡಾಯ). ಈ ಸೂಚನೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡಿದ್ದೇನೆ. ನಾನು ಹೇಳುವ ಲಕ್ಷಣಗಳು ಮತ್ತು ಈ ತಪಾಸಣೆಯ ವೈಟಲ್ಸ್ ಅನ್ನು RMP ಪರಿಶೀಲನೆಗೆ ಸಂಸ್ಕರಿಸಲು ಒಪ್ಪುತ್ತೇನೆ.",
        "consent_photo_label": "ದದ್ದು ಮತ್ತು ಚರ್ಮದ ಫೋಟೋ ಒಪ್ಪಿಗೆ (ಐಚ್ಛಿಕ). RMP ಪರಿಶೀಲನೆಗೆ ಕ್ಲೋಸ್-ಅಪ್ ಫೋಟೋಗೆ ನಾನು ಸ್ಪಷ್ಟವಾಗಿ ಅನುಮತಿಸುತ್ತೇನೆ. ಇದನ್ನು ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ ಕ್ಯಾಮೆರಾ ಆಫ್ ಆಗಿರುತ್ತದೆ.",
        "consent_notice": "VINEXA ಆರೈಕೆ ಮಾರ್ಗದರ್ಶನಕ್ಕೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ. ಇದು ಅರ್ಹ ವೈದ್ಯರ ಬದಲಿ ಅಲ್ಲ. ವೈದ್ಯಕೀಯ ತುರ್ತು ಸಂದರ್ಭದಲ್ಲಿ 108ಗೆ ಕರೆ ಮಾಡಿ.",
        "consent_status_title": "ಒಪ್ಪಿಗೆ ಸ್ಥಿತಿ",
        "status_need": "ಮುಂದುವರಿಯಲು ಕಡ್ಡಾಯ ಒಪ್ಪಿಗೆ ಅಗತ್ಯ.",
        "status_no_photo": "ಈ ಭೇಟಿಗೆ ಗೌಪ್ಯತಾ ಒಪ್ಪಿಗೆ ದಾಖಲಾಗಿದೆ. ದದ್ದು ಫೋಟೋಗೆ ಅನುಮತಿ ಇಲ್ಲ. ಕ್ಯಾಮೆರಾ ಆಫ್ ಆಗಿದೆ.",
        "status_photo": "ಈ ಭೇಟಿಗೆ ಗೌಪ್ಯತಾ ಒಪ್ಪಿಗೆ ದಾಖಲಾಗಿದೆ. ದದ್ದು ಫೋಟೋ ಮುಂದಿನ ಹಂತಕ್ಕೆ ಅನುಮತಿಯಾಗಿದೆ. ಈ ಪರದೆಯಲ್ಲಿ ಕ್ಯಾಮೆರಾ ಆನ್ ಆಗುವುದಿಲ್ಲ.",
        "consent_back": "ಹಿಂದೆ",
        "consent_continue": "ಒಪ್ಪಿ ಮುಂದುವರಿಯಿರಿ",
        "screen3_title": "ಪರದೆ 03 ಇನ್ನೂ ನಿರ್ಮಿಸಿಲ್ಲ",
        "screen3_body": "ನಿಮ್ಮ ಒಪ್ಪಿಗೆ ಈ ಭೇಟಿಗೆ ಮಾತ್ರ ಉಳಿದಿದೆ. ಮುಂದಿನ ಪರದೆಯನ್ನು ನೀವು ಅನುಮೋದಿಸಿದ ನಂತರ ಸೇರಿಸಲಾಗುತ್ತದೆ.",
        "screen3_back": "ಒಪ್ಪಿಗೆಗೆ ಹಿಂದಿರುಗಿ",
    },
}

# Shown in English at the bottom of Screen 02.
KEY_CAPABILITIES = (
    "Enforces a mandatory, non-bypassable consent gate covering DPDP Act 2023 "
    "data minimization, encrypted storage, RMP review scope, and explicit "
    "authorization for clinical rash photography prior to enabling the kiosk camera."
)

# Sample sentence for Screen 03. Speech recognition is not connected.
DEMO_TRANSCRIPT = (
    "I have had a mild fever and a dry, burning cough since yesterday morning. "
    "Also experiencing generalized body aches. No difficulty breathing. "
    "Took Paracetamol 650mg once. No known allergies."
)

# Shown in English at the bottom of Screen 03.
INTAKE_KEY_CAPABILITIES = (
    "Provides voice capture with visible active/standby recording state, "
    "editable live transcript confirmation, and structured symptom extraction "
    "where Confirmed, Unknown, and Denied states remain strictly separated "
    "without silent guessing."
)

# Screen 03 stays in English so the sample medical sentence is not translated.
INTAKE: dict[str, str] = {
    "intake_title": "VOICE SYMPTOM INTAKE",
    "intake_intro": "Speak clearly into the microphone. Tell us how you are feeling, where it hurts, and when it started.",
    "intake_standby_badge": "MICROPHONE STANDBY",
    "intake_active_badge": "MICROPHONE ACTIVE • LISTENING...",
    "intake_demo_note": "Demonstration only. Speech recognition is not connected, and the microphone stays off.",
    "intake_standby_status": "Press Start recording to see the listening state. No audio is captured.",
    "intake_active_status": "Recording state is on for this demonstration. The kiosk microphone is not on.",
    "intake_start": "Start recording",
    "intake_stop": "Stop recording",
    "intake_quote_empty": "No words captured yet.",
    "intake_transcript_label": "LIVE TRANSCRIPT (CONFIRM OR EDIT TEXT)",
    "intake_demo_caption": "Demonstration transcript. This is sample text, not your voice.",
    "intake_edit": "Edit text",
    "intake_edit_hint": "The box is your words. Change only what you want to correct. Confirm again after a change.",
    "intake_confirm": "Confirm transcript",
    "intake_confirmed_status": "Transcript confirmed. The original demonstration sentence is unchanged.",
    "intake_unconfirmed_status": "Not confirmed yet. Review the words, then confirm.",
    "intake_edited_note": "Edited. The original demonstration transcript is unchanged.",
    "intake_summary_title": "EXTRACTED SYMPTOM SUMMARY",
    "intake_summary_intro": "Demonstration labels for the sample sentence. Confirmed, Unknown, and Denied stay separate.",
    "intake_summary_wait": "Labels appear after the demonstration transcript is loaded. Nothing is marked before that.",
    "intake_summary_edited": "These pills still describe the original demonstration sentence only. They do not follow edits.",
    "intake_add_label": "Add a note in your own words. It stays as your note and is not turned into symptoms.",
    "intake_add_button": "Add missing information +",
    "intake_added_title": "Added by the patient",
    "intake_back": "Back to Consent",
    "intake_cancel": "Cancel session",
    "intake_emergency": "Emergency? If experiencing chest pain, severe breathlessness, or sudden weakness, press Emergency Assistance or call 108.",
    "intake_proceed": "Proceed to camera assessment",
    "screen4_title": "Screen 04 is not built yet",
    "screen4_body": "Camera assessment waits for your approval. The demonstration transcript from Screen 03 is still saved for this visit.",
    "screen4_back": "Back to voice intake",
    "state_confirmed": "Confirmed",
    "state_unknown": "Unknown",
    "state_denied": "Denied",
}

# Shown in English at the bottom of Screen 04.
CAMERA_KEY_CAPABILITIES = (
    "Activates the kiosk camera only during this step with guided framing "
    "brackets, real-time lighting/focus quality validation, retake/confirm "
    "controls (no image stored before confirmation), and automatic session "
    "wipe on exit."
)

# Screen 04 stays in English so the camera instructions match the design page.
CAMERA: dict[str, str] = {
    "camera_kicker": "AI HEALTHCARE INTELLIGENCE",
    "camera_clinic": "ANY TIME CLINIC • HEALTH ATM",
    "camera_pill_on": "Kiosk camera: on this step",
    "camera_pill_off": "Kiosk camera: off",
    "camera_pill_preview": "Kiosk camera: preview saved",
    "camera_step_title": "STEP 4: RASH CAMERA CAPTURE & PREVIEW",
    "camera_step_intro": "Align the affected skin area inside the framing brackets and capture.",
    "camera_live": "LIVE PREVIEW ACTIVE",
    "camera_position": "POSITION SKIN RASH WITHIN BRACKETS",
    "camera_need_permission": "Rash photography was not authorized on the privacy screen. The camera stays off. Go back to Screen 02 and tick the photography box if you want a photo.",
    "camera_preview_caption": "Captured preview. This picture is only in this visit's memory.",
    "camera_retry": "Try the camera again",
    "camera_quality": "This kiosk does not measure lighting or focus. Aim for: Proper Lighting • In Focus • Close-up View.",
    "camera_retake": "Retake Photo",
    "camera_confirm": "Confirm Photo & Continue",
    "camera_guide_title": "CAMERA CAPTURE GUIDE",
    "camera_guide_1": "Place forearm comfortably under the kiosk sensor camera.",
    "camera_guide_2": "Hold steady for automatic focus and optimal exposure.",
    "camera_guide_3": "Ensure the rash is clearly visible and centered.",
    "camera_privacy_title": "STRICT PATIENT PRIVACY & DATA PROTECTION",
    "camera_privacy_body": "Note: Your captured photo is used strictly for clinical assessment by a Registered Medical Practitioner (RMP). It is held only in this browser session and is not saved to disk or a database. Cancel clears it from this session. This demo cannot promise that the browser has erased every temporary copy.",
    "camera_next_title": "EXPECTED NEXT STEPS",
    "camera_next_body": "After confirmation, the system will assess image clarity and guide you through routine Health ATM vitals testing before routing to the RMP review queue.",
    "camera_emergency": "Emergency Alert: For chest pain, severe shortness of breath, or bleeding, press Emergency Call immediately.",
    "camera_emergency_button": "Emergency Call",
    "camera_timer_label": "Session Timer",
    "camera_help": "Help / Operator assistance",
    "camera_cancel": "Cancel Session",
    "camera_back": "Back",
    "screen5_title": "Screen 05 is not built yet",
    "screen5_body": "Vitals testing waits for your approval. The confirmed photo stays in this visit's memory until you cancel. It is not saved to disk.",
    "screen5_back": "Back to rash camera",
}

# Shown in English at the bottom of Screen 05.
TRIAGE_KEY_CAPABILITIES = (
    "Executes clinician-approved warning-sign triage rules before unlocking "
    "routine testing, displaying only permitted, calibrated tests: Hemoglobin (Hb), "
    "Lipid Profile, HbA1c, Random Blood Sugar (RBS), Blood Pressure, SpO2, and Temperature."
)

# Screen 05 stays in English. The profile and checks are sample text, not a clearance.
TRIAGE: dict[str, str] = {
    "triage_kicker": "AI HEALTHCARE INTELLIGENCE",
    "triage_clinic": "ANY TIME CLINIC • HEALTH ATM",
    "triage_session": "SESSION ID: ATC-2026-1042",
    "triage_site": "SITE: HYDERABAD • OXYGEN HOMES",
    "triage_help": "Help",
    "triage_battery": "Demonstration icon. This browser does not read a device battery.",
    "triage_banner_title": "DETERMINISTIC SAFETY TRIAGE: PASSED • NO EMERGENCY RED FLAGS DETECTED",
    "triage_banner_body": "Clinician-approved emergency triage protocols evaluated. No acute chest pain, dyspnea, or life-threatening symptoms reported. Patient is cleared to proceed with routine screening tests.",
    "triage_demo_chip": "DEMONSTRATION STATUS — sample text, not a clinical clearance.",
    "triage_protocol": "CLINICALLY VALIDATED PROTOCOL v1.2",
    "triage_profile_title": "PATIENT CLINICAL PROFILE & PATHWAY",
    "triage_patient_label": "Patient:",
    "triage_patient_name": "Karthik R.",
    "triage_patient_demo": "Male, 32",
    "triage_complaint_label": "Complaint:",
    "triage_complaint": "Localized rash & mild fatigue (2 days)",
    "triage_sample_note": "Sample profile. These rows are not calculated from the transcript.",
    "triage_checks_title": "Safety Checks Evaluated",
    "triage_check_1": "Acute chest pain / cardiac symptoms:",
    "triage_check_1_status": "ABSENT",
    "triage_check_2": "Shortness of breath / respiratory distress:",
    "triage_check_2_status": "ABSENT",
    "triage_check_3": "Severe sudden dizziness or confusion:",
    "triage_check_3_status": "ABSENT",
    "triage_check_4": "High fever / systemic toxic signs:",
    "triage_check_4_status": "ABSENT",
    "triage_check_5": "Image warning signs (Rash evaluation):",
    "triage_check_5_status": "NO URGENT CUES",
    "triage_pathway": "Pathway Approved: Non-Urgent Diagnostic Routine Screening",
    "triage_tests_title": "APPROVED SCREENING TESTS (CONNECTED ATC INSTRUMENTS)",
    "triage_tests_intro": "Only tests matching your symptom profile and connected, functional devices are permitted.",
    "triage_tests_demo": "Demonstration only. These instruments are not connected, and no measurement is taken on this screen.",
    "triage_status_demo": "DEMO",
    "triage_not_connected": "Not connected. No measurement is taken.",
    "triage_test_1_title": "Blood Pressure & Heart Rate • Digital Sphygmomanometer",
    "triage_test_1_protocol": "Protocol: 2-minute seated non-invasive cuff measurement. Evaluates systolic/diastolic pressure.",
    "triage_test_1_prep": "Required preparation: Rest arm on support, keep still.",
    "triage_test_1_device": "Device: ATC-BP-201 v1.4",
    "triage_test_2_title": "Blood Oxygen & Pulse • Connected Pulse Oximeter",
    "triage_test_2_protocol": "Protocol: Transcutaneous oxygen saturation (SpO₂) and pulse monitoring.",
    "triage_test_2_prep": "Required preparation: Insert index finger into sensor.",
    "triage_test_2_device": "Device: ATC-SPO2-305 v1.2",
    "triage_test_3_title": "Body Temperature • Non-Contact Infrared Thermometer",
    "triage_test_3_protocol": "Protocol: Infrared forehead thermal screening for core temperature validation.",
    "triage_test_3_prep": "Required preparation: Position forehead near guided sensor.",
    "triage_test_3_device": "Device: ATC-THERM-102 v2.1",
    "triage_back": "Back to History Review",
    "triage_cancel": "Cancel Session",
    "triage_store_note": "All raw instrument measurements are stored with device IDs and timestamps. Final results require Registered Medical Practitioner (RMP) oversight.",
    "triage_store_honest": "This demonstration does not record measurements.",
    "triage_start": "START GUIDED TESTS",
    "triage_estimate": "Estimated time: 4–5 minutes",
    "screen6_title": "Screen 06 is not built yet",
    "screen6_body": "Guided tests wait for your approval. No instrument is connected, and no measurement was taken.",
    "screen6_back": "Back to safety triage",
}

# Shown in English at the bottom of Screen 06.
EXECUTION_KEY_CAPABILITIES = (
    "Guides the patient through finger-prick POC cartridge insertion and vitals "
    "capture while validating units, timestamps, device IDs, and reference ranges "
    "for Hb, Lipid Profile, HbA1c, RBS, BP, SpO2, and Temperature."
)

# Screen 06 stays in English. The numbers are labelled samples, not device output.
EXECUTION: dict[str, str] = {
    "exec_kicker": "AI HEALTHCARE INTELLIGENCE",
    "exec_clinic": "ANY TIME CLINIC • HEALTH ATM",
    "exec_step_label": "STEP 6 OF 8: TEST EXECUTION & VALIDATION",
    "exec_session": "SESSION ID: ATC-2026-1042",
    "exec_site": "OXYGEN HOMES, HYDERABAD",
    "exec_help": "Operator Support",
    "exec_left_kicker": "GUIDED DEVICE INSTRUCTIONS",
    "exec_left_title": "TEST EXECUTION IN PROGRESS",
    "exec_left_intro": "Follow the on-screen steps for connected instruments.",
    "exec_step_1_title": "1. Blood Pressure Cuff",
    "exec_step_1_body": "Place cuff 2cm above elbow crease, rest arm flat, press START on kiosk armrest.",
    "exec_step_2_title": "2. Pulse Oximeter",
    "exec_step_2_body": "Insert index finger into the illuminated sensor clip, hold still for 10 seconds.",
    "exec_step_3_title": "3. Infrared Thermometer",
    "exec_step_3_body": "Face the optical forehead sensor at eye level, hold still for beep.",
    "exec_step_4_title": "4. Visual / Rash Reference Confirmation",
    "exec_step_4_body": "Camera check verified. Preprocessing clinical photo with sensor data.",
    "exec_reading_complete": "Reading Complete",
    "exec_reading_pending": "Pending",
    "exec_sample_button": "Use demonstration sample",
    "exec_pose_1": "Rest arm naturally",
    "exec_pose_2": "Breathe normally",
    "exec_pose_3": "Do not speak",
    "exec_right_kicker": "LIVE VALIDATED MEASUREMENT CARDS",
    "exec_right_title": "DEVICE READINGS & AUTOMATED CLINICAL VALIDATION",
    "exec_right_intro": "Measurements captured directly from calibrated Health ATM hardware.",
    "exec_demo_chip": "DEMO VALUE",
    "exec_not_patient": "Demonstration sample. Not a patient measurement.",
    "exec_pending_body": "No sample is loaded. This reading is not validated.",
    "exec_validated": "VALIDATED",
    "exec_direct": "Direct Device Output — demonstration label",
    "exec_time": "Timestamp: no device time was received.",
    "exec_card_1_title": "BLOOD PRESSURE (NIBP)",
    "exec_card_1_stable": "Reading stable — demonstration label",
    "exec_card_1_range": "Range check: Normal — demonstration label",
    "exec_card_1_cal": "Calibration current — demonstration label",
    "exec_card_2_title": "OXYGEN SATURATION (SpO₂)",
    "exec_card_2_signal": "Signal quality 100% — demonstration label",
    "exec_card_2_range": "Range check: Normal — demonstration label",
    "exec_card_2_wave": "Continuous wave verified — demonstration label",
    "exec_card_3_title": "BODY TEMPERATURE",
    "exec_card_3_accuracy": "Accuracy verified — demonstration label",
    "exec_card_3_range": "Range check: Normal — demonstration label",
    "exec_card_3_ambient": "Ambient calibration adjusted — demonstration label",
    "exec_banner_title": "ALL PRIORITY VITALS VALIDATED SUCCESSFULLY",
    "exec_banner_body": "Data provenance verified. No missing or out-of-range anomalies detected. Preparing clinical summary.",
    "exec_banner_demo": "DEMONSTRATION VALIDATION — not a clinical result.",
    "exec_banner_wait": "Demonstration sample is not complete. Pending readings are not validated.",
    "exec_cancel": "Cancel Session",
    "exec_repeat": "Repeat Test",
    "exec_notice": "These readings are demonstration samples. No ATC instrument is connected.",
    "exec_proceed": "VALIDATE & PROCEED TO SUMMARY",
    "screen7_title": "Screen 07 is not built yet",
    "screen7_body": "The clinical summary waits for your approval. No instrument was read, and the sample values stay labelled as a demonstration.",
    "screen7_back": "Back to test execution",
}

# Shown in English at the bottom of Screen 07.
SUMMARY_KEY_CAPABILITIES = (
    "Four-quadrant report strictly separating (1) Patient-Reported Facts, "
    "(2) Direct Measured Device Findings, (3) AI Interpretation with confirmed "
    "rash photo (clearly labelled as non-diagnostic), and (4) Clinician-Led Next "
    "Steps with print and QR download options."
)

# Screen 07 stays in English. The Karthik block is a sample, not this visit.
SUMMARY: dict[str, str] = {
    "sum_clinic": "ANY TIME CLINIC • HEALTH ATM",
    "sum_step_label": "STEP 7: PATIENT HEALTH SUMMARY & NEXT STEPS",
    "sum_session": "SESSION ID: ATC-2026-1104",
    "sum_session_note": "Demonstration session id. Not a live visit id.",
    "sum_site": "Oxygen Homes, Hyderabad",
    "sum_clock": "Demonstration clock — no visit time was recorded.",
    "sum_demo_profile": "Demonstration profile — not confirmed for this visit.",
    "sum_patient_line": "Patient Information: Karthik R. | Age: 32 | Male",
    "sum_complaint_label": "Chief Complaint:",
    "sum_complaint": "Intense itching, localized erythematous rash on right forearm for 2 days.",
    "sum_history_label": "Onset & History:",
    "sum_history": "Started approximately 48 hours after outdoor activity. No systemic symptoms, no fever, no breathing difficulty, no known allergies.",
    "sum_confirmed_badge": "CONFIRMED BY PATIENT",
    "sum_confirmed_title": "Words confirmed on Screen 03",
    "sum_nothing_confirmed": "Nothing from this visit was confirmed by the patient.",
    "sum_device_strip": "DIRECT INSTRUMENT READINGS • VERIFIED HARDWARE CAPTURE — sample wording, not a device check.",
    "sum_demo_chip": "DEMO VALUE",
    "sum_pending": "Pending",
    "sum_no_time": "Timestamp: no device time was received.",
    "sum_device_footer": "Sample wording: Captured directly from connected ATC Health ATM devices. Quality: Verified, no errors. These are not verified hardware readings.",
    "sum_bp_label": "Blood Pressure:",
    "sum_ox_label": "Blood Oxygen:",
    "sum_temp_label": "Body Temperature:",
    "sum_ai_strip": "AI-GUIDED CARE NAVIGATION • NOT A CLINICAL DIAGNOSIS • REQUIRES RMP REVIEW",
    "sum_ai_sample": "Sample wording. This kiosk did not analyze the photo, and this is not a diagnosis.",
    "sum_observe_label": "Preliminary Observation:",
    "sum_observe": "Visual assessment of localized forearm photograph suggests a possible mild skin irritation pattern.",
    "sum_safety_label": "Clinical Safety Check:",
    "sum_safety": "No systemic red flags detected in the demonstration information. Vital signs should be reviewed against appropriate clinical reference ranges.",
    "sum_disclaimer": "This AI summary assists care navigation and cannot prescribe, treat, or replace professional medical judgment.",
    "sum_no_photo": "No rash photo is in this visit.",
    "sum_photo_caption": "Photo from this visit. Held only in browser memory.",
    "sum_next_kicker": "CLINICIAN-LED CARE NAVIGATION",
    "sum_next_note": "General steps for a clinician to review. Not a prescription.",
    "sum_next_1": "Registered Medical Practitioner (RMP) Review: Case routed to attending on-call physician for review.",
    "sum_next_2": "Specialist Follow-up: Dermatologist consultation may be recommended if erythema or pruritus worsens or persists beyond 48 hours.",
    "sum_next_3": "General Care: Avoid scratching; avoid topical irritants; wash affected area gently.",
    "sum_next_4": "Emergency Guidance: If you experience swelling of face/lips, shortness of breath, or spreading hives, seek emergency care immediately.",
    "sum_exit": "Your session is complete. The local kiosk data will securely clear once you exit.",
    "sum_exit_honest": "Finish clears this visit's memory. This demo cannot promise that the browser has erased every temporary copy.",
    "sum_print": "PRINT HEALTH REPORT",
    "sum_print_note": "Opens the browser print window. No kiosk printer is connected.",
    "sum_qr": "GET QR CODE ON PHONE",
    "sum_qr_note": "Scan QR to Download PDF is not available. No report file is created.",
    "sum_finish": "FINISH & RESET KIOSK",
    "sum_back": "Back to Vitals",
    "sum_s1": "SECTION 1: PATIENT-REPORTED FACTS",
    "sum_s2": "SECTION 2: MEASURED DEVICE FINDINGS",
    "sum_s3": "SECTION 3: AI INTERPRETATION (NOT A DIAGNOSIS)",
    "sum_s4": "SECTION 4: RECOMMENDED NEXT STEPS & RMP REVIEW",
}

# Shown in English at the bottom of Screen 08.
CLOSURE_KEY_CAPABILITIES = (
    "Confirms completion of the health check, verifies permanent deletion of "
    "temporary transcripts, rash images, and local caches from the kiosk terminal "
    "for cross-patient privacy, and resets cleanly to the home screen."
)

# Screen 08 stays in English. Statuses say what this app actually did.
CLOSURE: dict[str, str] = {
    "close_kicker": "AI HEALTHCARE INTELLIGENCE",
    "close_clinic": "ANY TIME CLINIC • HEALTH ATM",
    "close_title": "SCREEN 8: SESSION CLOSURE & THANK YOU",
    "close_session": "SESSION ID: ATC-2026-1042 • COMPLETED",
    "close_session_note": "Demonstration session id. Not a live visit id.",
    "close_clock": "Demonstration clock — no completion time was recorded.",
    "close_site": "Hyderabad • Oxygen Homes",
    "close_thanks": "Thank You for Visiting VINEXA Health ATM — Visit Again!",
    "close_subtitle": "Your health check session is complete. Smarter care for a healthier tomorrow.",
    "close_privacy_title": "Session Ended & Personal Data Cleared for Next Patient",
    "close_privacy_body": "This visit's transcript, photo, consent, and sample readings were cleared from this browser session. This app does not write those to disk, so there is no temporary file to delete. It cannot promise that the browser has erased every temporary copy.",
    "close_card_report": "REPORT",
    "close_card_report_status": "NOT SENT",
    "close_card_report_body": "No report was sent to a mobile number.",
    "close_card_vitals": "VITALS",
    "close_card_vitals_status": "NOT SAVED",
    "close_card_vitals_body": "BP, SpO₂, and temperature were not written to a file.",
    "close_card_rmp": "RMP",
    "close_card_rmp_status": "NOT SENT",
    "close_card_rmp_body": "No clinician was notified.",
    "close_home": "RETURN TO HOME",
    "close_timer": "Kiosk will reset automatically in 15 seconds",
    "close_timer_honest": "Automatic reset is not running. Press Return to Home.",
    "close_print": "Print Receipt / Summary",
    "close_print_note": "Opens the browser print window. No receipt printer is connected.",
    "close_footer": "VINEXA AI Healthcare Intelligence Platform • Any Time Clinic Ecosystem • For emergency services call 108",
    "close_closed": "8. Session Closed",
}


def get_copy(language: str) -> dict[str, str | list[str]]:
    """Return the sentences for the selected language, plus English Screens 03 through 08."""
    code = language if language in TEXT else "en"
    data: dict[str, str | list[str]] = dict(TEXT[code])
    data.update(CONSENT[code])
    data.update(INTAKE)
    data.update(CAMERA)
    data.update(TRIAGE)
    data.update(EXECUTION)
    data.update(SUMMARY)
    data.update(CLOSURE)
    data["help_lines"] = HELP[code]
    data["emergency_lines"] = EMERGENCY[code]
    return data
