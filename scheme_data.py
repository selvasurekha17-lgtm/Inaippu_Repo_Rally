"""
Official government scheme dataset for INAIPPU.
All scheme details, eligibility rules, exclusions, and official URLs are stored here
so they can be reviewed, verified, and updated independently of application logic.
"""

SCHEMES = [
    {
        "id": "pm-kisan",
        "level": "central",
        "state": "All",
        "category": "farmer",
        "official_url": "https://pmkisan.gov.in",
        "source": "Ministry of Agriculture & Farmers Welfare (pmkisan.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
            "ta": "பிஎம்-கிசான் (பிரதமர் விவசாயிகள் கௌரவ நிதி)",
            "hi": "पीएम-किसान (प्रधानमंत्री किसान सम्मान निधि)",
        },
        "target_audience": {
            "en": "Landholding Farmer Families",
            "ta": "விவசாய நிலம் வைத்திருக்கும் விவசாயக் குடும்பங்கள்",
            "hi": "कृषि भूमि वाले किसान परिवार",
        },
        "benefit_summary": {
            "en": "₹6,000 per year in three equal installments of ₹2,000 via Direct Benefit Transfer (DBT).",
            "ta": "நேரடி பணப் பரிமாற்றம் (DBT) மூலம் ஆண்டுக்கு ₹6,000 (தலா ₹2,000 வீதம் 3 தவணைகள்).",
            "hi": "प्रत्यक्ष लाभ अंतरण (DBT) के माध्यम से प्रति वर्ष ₹6,000 (₹2,000 की तीन समान किश्तों में)।",
        },
        "about": {
            "en": "PM-KISAN is a Central Sector scheme to supplement the financial needs of landholding farmer families in procuring agricultural inputs and meeting domestic needs.",
            "ta": "விவசாய இடுபொருட்கள் வாங்கவும் குடும்பத் தேவைகளைப் பூர்த்தி செய்யவும் நிலம் வைத்திருக்கும் விவசாயக் குடும்பங்களுக்கு நிதியுதவி வழங்கும் மத்திய அரசுத் திட்டம்.",
            "hi": "पीएम-किसान एक केंद्रीय क्षेत्र की योजना है जो भूमिधारक किसान परिवारों को कृषि आदानों और घरेलू जरूरतों के लिए वित्तीय सहायता प्रदान करती है।",
        },
        "benefits_list": {
            "en": [
                "₹6,000 annual income support per eligible farmer family.",
                "Disbursed in three ₹2,000 installments every four months.",
                "Transferred directly to Aadhaar-seeded bank accounts.",
            ],
            "ta": [
                "தகுதியுள்ள விவசாயக் குடும்பத்திற்கு ஆண்டுக்கு ₹6,000 நிதியுதவி.",
                "நான்கு மாதங்களுக்கு ஒருமுறை ₹2,000 வீதம் 3 தவணைகளில் வழங்கப்படும்.",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்கில் நேரடியாக வரவு வைக்கப்படும்.",
            ],
            "hi": [
                "पात्र किसान परिवार को प्रति वर्ष ₹6,000 की आय सहायता।",
                "हर चार महीने में ₹2,000 की तीन किश्तों में वितरण।",
                "आधार से जुड़े बैंक खाते में सीधे हस्तांतरण।",
            ],
        },
        "documents": {
            "en": [
                "Aadhaar Card (for e-KYC verification on the official portal)",
                "Land ownership / cultivable land records (Patta / Chitta / RoR)",
                "Aadhaar-seeded Bank Account details",
                "Mobile number for OTP verification",
            ],
            "ta": [
                "ஆதார் அட்டை (அதிகாரப்பூர்வ தளத்தில் e-KYC சரிபார்ப்பிற்கு)",
                "நில உரிமை ஆவணங்கள் (பட்டா / சிட்டா)",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்கு விவரங்கள்",
                "OTP சரிபார்ப்பிற்கான கைபேசி எண்",
            ],
            "hi": [
                "आधार कार्ड (आधिकारिक पोर्टल पर ई-केवाईसी सत्यापन के लिए)",
                "भूमि स्वामित्व / कृषि भूमि के दस्तावेज (खतौनी/पट्टा)",
                "आधार से जुड़ा बैंक खाता विवरण",
                "ओटीपी सत्यापन के लिए मोबाइल नंबर",
            ],
        },
        "steps": {
            "en": [
                "Visit the official PM-KISAN portal (pmkisan.gov.in).",
                "Select 'New Farmer Registration' under Farmers Corner, or visit a nearby Common Service Centre (CSC).",
                "Enter your details and upload land record information as guided on the portal.",
                "Complete mandatory e-KYC using Aadhaar OTP or biometric verification.",
                "Track application and installment status under 'Know Your Status'.",
            ],
            "ta": [
                "அதிகாரப்பூர்வ PM-KISAN இணையதளத்திற்குச் (pmkisan.gov.in) செல்லவும்.",
                "'Farmers Corner' கீழ் 'New Farmer Registration' என்பதைத் தேர்ந்தெடுக்கவும் அல்லது அருகிலுள்ள CSC மையத்தை அணுகவும்.",
                "வழிகாட்டுதலின்படி உங்கள் விவரங்கள் மற்றும் நில ஆவணத் தகவல்களைப் பதிவேற்றவும்.",
                "ஆதார் OTP அல்லது பயோமெட்ரிக் மூலம் கட்டாய e-KYC-ஐ முடிக்கவும்.",
                "'Know Your Status' பகுதியில் விண்ணப்ப நிலையைச் சரிபார்க்கவும்.",
            ],
            "hi": [
                "आधिकारिक पीएम-किसान पोर्टल (pmkisan.gov.in) पर जाएं।",
                "'Farmers Corner' में 'New Farmer Registration' चुनें या नजदीकी कॉमन सर्विस सेंटर (CSC) पर जाएं।",
                "पोर्टल के निर्देशानुसार अपना विवरण और भूमि रिकॉर्ड जानकारी दर्ज करें।",
                "आधार ओटीपी या बायोमेट्रिक के माध्यम से अनिवार्य ई-केवाईसी पूरा करें।",
                "'Know Your Status' में आवेदन और किश्त की स्थिति ट्रैक करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "occupation",
                "op": "eq",
                "value": "farmer",
                "label": {
                    "en": "Applicant is a farmer",
                    "ta": "விண்ணப்பதாரர் ஒரு விவசாயி",
                    "hi": "आवेदक एक किसान है",
                },
            },
            {
                "field": "age",
                "op": "gte",
                "value": 18,
                "label": {
                    "en": "Applicant is at least 18 years old",
                    "ta": "விண்ணப்பதாரர் குறைந்தபட்சம் 18 வயதுடையவர்",
                    "hi": "आवेदक की आयु कम से कम 18 वर्ष है",
                },
            },
            {
                "field": "owns_cultivable_land",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Farmer family owns cultivable land",
                    "ta": "விவசாயக் குடும்பம் சாகுபடி நிலம் வைத்திருக்கிறது",
                    "hi": "किसान परिवार के पास कृषि योग्य भूमि है",
                },
            },
        ],
        "exclusion_conditions": [
            {
                "field": "is_income_tax_payer",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Excluded if any family member paid income tax in the last assessment year",
                    "ta": "கடந்த மதிப்பீட்டு ஆண்டில் வருமான வரி செலுத்தியவர்கள் தகுதியற்றவர்கள்",
                    "hi": "पिछले मूल्यांकन वर्ष में आयकर भरने वाले परिवार अपात्र हैं",
                },
            },
            {
                "field": "is_govt_employee",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Excluded if serving/retired government officer or regular employee (except Group D/MTS)",
                    "ta": "அரசு ஊழியர்கள் / ஓய்வூதியதாரர்கள் (Group D/MTS தவிர) தகுதியற்றவர்கள்",
                    "hi": "सेवारत या सेवानिवृत्त सरकारी कर्मचारी (ग्रुप D/MTS को छोड़कर) अपात्र हैं",
                },
            },
        ],
        "required_fields": ["occupation", "age", "owns_cultivable_land", "is_income_tax_payer", "is_govt_employee"],
    },
    {
        "id": "ab-pmjay",
        "level": "central",
        "state": "All",
        "category": "senior_citizen",
        "official_url": "https://pmjay.gov.in",
        "source": "National Health Authority (pmjay.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "Ayushman Bharat PM-JAY (Senior Citizens 70+ Cover)",
            "ta": "ஆயுஷ்மான் பாரத் PM-JAY (70+ மூத்த குடிமக்கள் மருத்துவக் காப்பீடு)",
            "hi": "आयुष्मान भारत पीएम-जेएवाई (70+ वरिष्ठ नागरिक स्वास्थ्य कवर)",
        },
        "target_audience": {
            "en": "All Senior Citizens aged 70+ (and eligible SECC households)",
            "ta": "70 வயது மற்றும் அதற்கு மேற்பட்ட அனைத்து மூத்த குடிமக்கள்",
            "hi": "70 वर्ष और उससे अधिक आयु के सभी वरिष्ठ नागरिक",
        },
        "benefit_summary": {
            "en": "Cashless health coverage up to ₹5 lakh per year for secondary and tertiary hospitalization.",
            "ta": "அரசு மற்றும் அங்கீகரிக்கப்பட்ட தனியார் மருத்துவமனைகளில் ஆண்டுக்கு ₹5 லட்சம் வரை கட்டணமில்லா சிகிச்சை.",
            "hi": "सूचीबद्ध अस्पतालों में भर्ती होने पर प्रति वर्ष ₹5 लाख तक का कैशलेस स्वास्थ्य कवर।",
        },
        "about": {
            "en": "Ayushman Bharat Pradhan Mantri Jan Arogya Yojana provides financial protection against high medical costs. Under the 70+ expansion, all citizens aged 70 years and above are eligible regardless of income.",
            "ta": "அதிக மருத்துவச் செலவுகளிலிருந்து பாதுகாக்க ஆயுஷ்மான் பாரத் திட்டம் செயல்படுத்தப்படுகிறது. 70 வயதுக்கு மேற்பட்ட அனைத்துக் குடிமக்களும் வருமான வரம்பின்றி இத்திட்டத்தில் பயன்பெறலாம்.",
            "hi": "आयुष्मान भारत प्रधानमंत्री जन आरोग्य योजना उच्च चिकित्सा खर्चों से वित्तीय सुरक्षा प्रदान करती है। 70+ विस्तार के तहत, 70 वर्ष और उससे अधिक आयु के सभी नागरिक आय की परवाह किए बिना पात्र हैं।",
        },
        "benefits_list": {
            "en": [
                "Up to ₹5 lakh per year cashless hospitalization cover.",
                "Covers pre-existing diseases from day one.",
                "Portable across empanelled public and private hospitals in India.",
            ],
            "ta": [
                "ஆண்டுக்கு ₹5 லட்சம் வரை கட்டணமில்லா மருத்துவமனை சிகிச்சை.",
                "முன்பே உள்ள நோய்களுக்கும் முதல் நாளிலிருந்தே காப்பீடு உண்டு.",
                "இந்தியா முழுவதும் உள்ள அங்கீகரிக்கப்பட்ட மருத்துவமனைகளில் பயன்படுத்தலாம்.",
            ],
            "hi": [
                "प्रति वर्ष ₹5 लाख तक का कैशलेस अस्पताल में भर्ती कवर।",
                "पहले से मौजूद बीमारियों को पहले दिन से कवर किया जाता है।",
                "भारत भर के सूचीबद्ध सरकारी और निजी अस्पतालों में मान्य।",
            ],
        },
        "documents": {
            "en": [
                "Aadhaar Card (for age and identity verification)",
                "Mobile number for OTP login on beneficiary.nha.gov.in",
                "Ration Card / Family ID (if linking family record)",
            ],
            "ta": [
                "ஆதார் அட்டை (வயது மற்றும் அடையாளச் சரிபார்ப்பிற்கு)",
                "beneficiary.nha.gov.in தளத்தில் OTP உள்நுழைவிற்கான கைபேசி எண்",
                "குடும்ப அட்டை (தேவைப்பட்டால்)",
            ],
            "hi": [
                "आधार कार्ड (आयु और पहचान सत्यापन के लिए)",
                "beneficiary.nha.gov.in पर ओटीपी लॉगिन के लिए मोबाइल नंबर",
                "राशन कार्ड / परिवार आईडी (यदि लागू हो)",
            ],
        },
        "steps": {
            "en": [
                "Visit pmjay.gov.in or the beneficiary portal (beneficiary.nha.gov.in).",
                "Log in with your mobile number and OTP.",
                "Verify eligibility for Senior Citizen (70+) or SECC household category.",
                "Complete e-KYC to download your Ayushman Vaya Vandana / Ayushman Card.",
            ],
            "ta": [
                "pmjay.gov.in அல்லது beneficiary.nha.gov.in இணையதளத்திற்குச் செல்லவும்.",
                "உங்கள் கைபேசி எண் மற்றும் OTP மூலம் உள்நுழையவும்.",
                "மூத்த குடிமக்கள் (70+) அல்லது SECC குடும்பத் தகுதியைச் சரிபார்க்கவும்.",
                "e-KYC முடித்து உங்கள் ஆயுஷ்மான் அட்டையைப் பதிவிறக்கம் செய்யவும்.",
            ],
            "hi": [
                "pmjay.gov.in या लाभार्थी पोर्टल (beneficiary.nha.gov.in) पर जाएं।",
                "अपने मोबाइल नंबर और ओटीपी से लॉगिन करें।",
                "वरिष्ठ नागरिक (70+) या SECC परिवार श्रेणी के लिए पात्रता सत्यापित करें।",
                "अपना आयुष्मान कार्ड डाउनलोड करने के लिए ई-केवाईसी पूरा करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "age",
                "op": "gte",
                "value": 70,
                "label": {
                    "en": "Applicant is aged 70 years or older (universal senior citizen cover)",
                    "ta": "விண்ணப்பதாரர் 70 வயது அல்லது அதற்கு மேற்பட்டவர்",
                    "hi": "आवेदक की आयु 70 वर्ष या उससे अधिक है",
                },
            }
        ],
        "exclusion_conditions": [],
        "required_fields": ["age"],
    },
    {
        "id": "nsp-scholarships",
        "level": "central",
        "state": "All",
        "category": "student",
        "official_url": "https://scholarships.gov.in",
        "source": "National Scholarship Portal (scholarships.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "National Scholarship Portal (NSP) — Central & Merit/Means Scholarships",
            "ta": "தேசிய உதவித்தொகை தளம் (NSP) — மாணவர் கல்வி உதவித்தொகைகள்",
            "hi": "राष्ट्रीय छात्रवृत्ति पोर्टल (NSP) — केंद्रीय छात्रवृत्ति योजनाएं",
        },
        "target_audience": {
            "en": "School, College, and University Students",
            "ta": "பள்ளி, கல்லூரி மற்றும் பல்கலைக்கழக மாணவர்கள்",
            "hi": "स्कूल, कॉलेज और विश्वविद्यालय के छात्र",
        },
        "benefit_summary": {
            "en": "Single-window portal for Central, UGC, AICTE, and State scholarships transferred via DBT.",
            "ta": "மத்திய, மாநில, UGC மற்றும் AICTE கல்வி உதவித்தொகைகளுக்கு ஒரே தளத்தில் விண்ணப்பிக்கும் வசதி.",
            "hi": "केंद्रीय, यूजीसी, एआईसीटीई और राज्य छात्रवृत्ति के लिए एकल-खिड़की पोर्टल (DBT द्वारा भुगतान)।",
        },
        "about": {
            "en": "The National Scholarship Portal (NSP) brings together pre-matric, post-matric, and merit-cum-means scholarships from multiple ministries into one transparent digital platform.",
            "ta": "பல்வேறு அமைச்சகங்களின் பள்ளி மற்றும் கல்லூரி கல்வி உதவித்தொகைத் திட்டங்களை ஒரே வெளிப்படையான தளத்தில் NSP வழங்குகிறது.",
            "hi": "राष्ट्रीय छात्रवृत्ति पोर्टल (NSP) विभिन्न मंत्रालयों की प्री-मैट्रिक, पोस्ट-मैट्रिक और मेरिट-कम-मीन्स छात्रवृत्ति को एक पारदर्शी मंच पर लाता है।",
        },
        "benefits_list": {
            "en": [
                "One-Time Registration (OTR) valid across academic years.",
                "Direct Benefit Transfer to Aadhaar-seeded student bank account.",
                "Built-in eligibility checker and PFMS payment tracking.",
            ],
            "ta": [
                "கல்வி ஆண்டுகள் முழுவதும் செல்லுபடியாகும் ஒருமுறை பதிவு (OTR).",
                "மாணவரின் ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்கிற்கு நேரடி உதவித்தொகை.",
                "உள்ளமைக்கப்பட்ட தகுதி சரிபார்ப்பு மற்றும் PFMS பணம் கண்காணிப்பு.",
            ],
            "hi": [
                "शैक्षणिक वर्षों में मान्य वन-टाइम रजिस्ट्रेशन (OTR)।",
                "छात्र के आधार-सीडेड बैंक खाते में सीधा लाभ अंतरण।",
                "अंतर्निहित पात्रता जांच और PFMS भुगतान ट्रैकिंग।",
            ],
        },
        "documents": {
            "en": [
                "Aadhaar Card / Enrolment ID for One-Time Registration (OTR)",
                "Previous academic mark sheets & current institution bonafide/ID",
                "Family income certificate & community certificate (scheme-dependent)",
                "Aadhaar-seeded Bank Account passbook",
            ],
            "ta": [
                "ஒருமுறை பதிவிற்கான (OTR) ஆதார் அட்டை",
                "முந்தைய மதிப்பெண் சான்றிதழ் & தற்போதைய கல்வி நிறுவன சான்று",
                "குடும்ப வருமானச் சான்றிதழ் & சாதிச் சான்றிதழ் (திட்டத்தைப் பொறுத்து)",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கி கணக்குப் புத்தகம்",
            ],
            "hi": [
                "ओटीआर (OTR) के लिए आधार कार्ड",
                "पिछली कक्षा की अंकतालिका और वर्तमान संस्थान का प्रमाण पत्र",
                "परिवार आय प्रमाण पत्र और जाति प्रमाण पत्र (योजना के अनुसार)",
                "आधार से जुड़ा बैंक खाता पासबुक",
            ],
        },
        "steps": {
            "en": [
                "Visit scholarships.gov.in and complete One-Time Registration (OTR).",
                "Log in with your OTR ID and fill in academic and personal details.",
                "Select the specific Central or State scholarship scheme shown as eligible.",
                "Upload required documents and submit for institutional verification.",
            ],
            "ta": [
                "scholarships.gov.in தளத்திற்குச் சென்று ஒருமுறை பதிவை (OTR) முடிக்கவும்.",
                "OTR எண் மூலம் உள்நுழைந்து கல்வி மற்றும் தனிப்பட்ட விவரங்களை நிரப்பவும்.",
                "தகுதியான மத்திய அல்லது மாநில உதவித்தொகைத் திட்டத்தைத் தேர்ந்தெடுக்கவும்.",
                "தேவையான ஆவணங்களைப் பதிவேற்றி கல்வி நிறுவன சரிபார்ப்பிற்கு சமர்ப்பிக்கவும்.",
            ],
            "hi": [
                "scholarships.gov.in पर जाएं और वन-टाइम रजिस्ट्रेशन (OTR) पूरा करें।",
                "अपने OTR नंबर से लॉगिन करें और शैक्षणिक विवरण भरें।",
                "पात्र के रूप में दिखाई गई केंद्रीय या राज्य छात्रवृत्ति योजना चुनें।",
                "आवश्यक दस्तावेज अपलोड करें और संस्थान सत्यापन के लिए सबमिट करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "occupation",
                "op": "eq",
                "value": "student",
                "label": {
                    "en": "Applicant is a student",
                    "ta": "விண்ணப்பதாரர் ஒரு மாணவர்",
                    "hi": "आवेदक एक छात्र है",
                },
            },
            {
                "field": "enrolled_higher_education",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Currently enrolled in school, college, or recognized institution",
                    "ta": "தற்போது பள்ளி அல்லது அங்கீகரிக்கப்பட்ட கல்லூரியில் பயின்று வருகிறார்",
                    "hi": "वर्तमान में स्कूल, कॉलेज या मान्यता प्राप्त संस्थान में नामांकित है",
                },
            },
        ],
        "exclusion_conditions": [
            {
                "field": "annual_family_income",
                "op": "eq",
                "value": "above_8_lakh",
                "label": {
                    "en": "Most means-tested NSP scholarships exclude families with annual income above ₹8 lakh",
                    "ta": "பெரும்பாலான வருமான அடிப்படையிலான உதவித்தொகைகள் ஆண்டு வருமானம் ₹8 லட்சத்திற்கு மேல் உள்ளவர்களுக்குப் பொருந்தாது",
                    "hi": "अधिकांश आय-आधारित एनएसपी छात्रवृत्ति ₹8 लाख से अधिक वार्षिक आय वाले परिवारों के लिए नहीं हैं",
                },
            }
        ],
        "required_fields": ["occupation", "enrolled_higher_education", "annual_family_income"],
    },
    {
        "id": "pm-svanidhi",
        "level": "central",
        "state": "All",
        "category": "business_owner",
        "official_url": "https://pmsvanidhi.mohua.gov.in",
        "source": "Ministry of Housing & Urban Affairs (pmsvanidhi.mohua.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "PM SVANidhi (Street Vendor's AtmaNirbhar Nidhi)",
            "ta": "பிஎம் ஸ்வநிதி (சாலையோர வியாபாரிகள் தற்சார்பு நிதி)",
            "hi": "पीएम स्वनिधि (स्ट्रीट वेंडर आत्मनिर्भर निधि)",
        },
        "target_audience": {
            "en": "Urban Street Vendors & Small Hawkers",
            "ta": "நகர்ப்புற சாலையோர வியாபாரிகள்",
            "hi": "शहरी स्ट्रीट वेंडर और छोटे फेरीवाले",
        },
        "benefit_summary": {
            "en": "Collateral-free working capital loans (₹10,000 -> ₹20,000 -> ₹50,000) with 7% interest subsidy.",
            "ta": "பிணையில்லாத தொழில் கடன் (₹10,000 -> ₹20,000 -> ₹50,000) மற்றும் 7% வட்டி மானியம்.",
            "hi": "बिना गारंटी कार्यशील पूंजी ऋण (₹10,000 -> ₹20,000 -> ₹50,000) और 7% ब्याज सब्सिडी।",
        },
        "about": {
            "en": "PM SVANidhi provides affordable, collateral-free working capital loans to street vendors to restart and grow their livelihoods, along with digital payment cashback incentives.",
            "ta": "சாலையோர வியாபாரிகள் தங்கள் வாழ்வாதாரத்தை மேம்படுத்த பிணையில்லாத குறைந்த வட்டி தொழில் கடன் மற்றும் டிஜிட்டல் பரிவர்த்தனை ஊக்கத்தொகை வழங்கும் திட்டம்.",
            "hi": "पीएम स्वनिधि स्ट्रीट वेंडरों को अपना व्यवसाय बढ़ाने के लिए बिना गारंटी कार्यशील पूंजी ऋण और डिजिटल भुगतान पर कैशबैक प्रदान करती है।",
        },
        "benefits_list": {
            "en": [
                "1st loan up to ₹10,000; 2nd up to ₹20,000; 3rd up to ₹50,000 on timely repayment.",
                "7% per annum interest subsidy credited quarterly.",
                "Digital transaction cashback up to ₹100 per month.",
            ],
            "ta": [
                "முதல் கடன் ₹10,000; சரியான நேரத்தில் திருப்பிச் செலுத்தினால் ₹20,000 மற்றும் ₹50,000 வரை கடன்.",
                "ஆண்டுக்கு 7% வட்டி மானியம் காலாண்டுக்கு ஒருமுறை வரவு வைக்கப்படும்.",
                "டிஜிட்டல் பரிவர்த்தனைகளுக்கு மாதம் ₹100 வரை கேஷ்பேக்.",
            ],
            "hi": [
                "समय पर चुकाने पर क्रमशः ₹10,000, ₹20,000 और ₹50,000 तक का ऋण।",
                "तिमाही आधार पर 7% वार्षिक ब्याज सब्सिडी।",
                "डिजिटल लेनदेन पर प्रति माह ₹100 तक का कैशबैक।",
            ],
        },
        "documents": {
            "en": [
                "Certificate of Vending / ID Card from Urban Local Body (or Letter of Recommendation)",
                "Aadhaar Card & Voter ID / identity proof",
                "Active Bank Account & mobile number linked to Aadhaar",
            ],
            "ta": [
                "நகராட்சி/மாநகராட்சி வழங்கிய விற்பனைச் சான்றிதழ் / அடையாள அட்டை (அல்லது பரிந்துரைக் கடிதம்)",
                "ஆதார் அட்டை மற்றும் அடையாளச் சான்று",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்கு & கைபேசி எண்",
            ],
            "hi": [
                "शहरी स्थानीय निकाय द्वारा जारी वेंडिंग प्रमाणपत्र / आईडी कार्ड (या अनुशंसा पत्र)",
                "आधार कार्ड और पहचान प्रमाण",
                "आधार से जुड़ा सक्रिय बैंक खाता और मोबाइल नंबर",
            ],
        },
        "steps": {
            "en": [
                "Visit pmsvanidhi.mohua.gov.in or a nearby Common Service Centre (CSC).",
                "Select your loan tranche (₹10,000 / ₹20,000 / ₹50,000) and verify mobile via OTP.",
                "Enter Vending Certificate or Letter of Recommendation details.",
                "Submit application to your preferred lending institution.",
            ],
            "ta": [
                "pmsvanidhi.mohua.gov.in தளத்திற்குச் செல்லவும் அல்லது அருகிலுள்ள CSC மையத்தை அணுகவும்.",
                "கடன் தொகையைத் தேர்ந்தெடுத்து கைபேசி OTP மூலம் சரிபார்க்கவும்.",
                "விற்பனைச் சான்றிதழ் அல்லது பரிந்துரைக் கடித விவரங்களை உள்ளிடவும்.",
                "விரும்பிய வங்கி/நிதி நிறுவனத்திற்கு விண்ணப்பத்தைச் சமர்ப்பிக்கவும்.",
            ],
            "hi": [
                "pmsvanidhi.mohua.gov.in पर जाएं या नजदीकी सीएससी (CSC) केंद्र पर जाएं।",
                "ऋण श्रेणी चुनें और मोबाइल ओटीपी से सत्यापित करें।",
                "वेंडिंग सर्टिफिकेट या अनुशंसा पत्र का विवरण दर्ज करें।",
                "अपने पसंदीदा बैंक/ऋण संस्थान को आवेदन जमा करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "occupation",
                "op": "in",
                "value": ["business_owner", "worker"],
                "label": {
                    "en": "Applicant is a small business owner or worker",
                    "ta": "விண்ணப்பதாரர் சிறு வியாபாரி அல்லது தொழிலாளி",
                    "hi": "आवेदक एक छोटा व्यवसायी या श्रमिक है",
                },
            },
            {
                "field": "age",
                "op": "gte",
                "value": 18,
                "label": {
                    "en": "Applicant is at least 18 years old",
                    "ta": "விண்ணப்பதாரர் குறைந்தபட்சம் 18 வயதுடையவர்",
                    "hi": "आवेदक की आयु कम से कम 18 वर्ष है",
                },
            },
            {
                "field": "is_street_vendor",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Operates as an urban street vendor / hawker",
                    "ta": "நகர்ப்புற சாலையோர வியாபாரியாகப் பணிபுரிகிறார்",
                    "hi": "शहरी स्ट्रीट वेंडर / फेरीवाले के रूप में कार्यरत है",
                },
            },
        ],
        "exclusion_conditions": [],
        "required_fields": ["occupation", "age", "is_street_vendor"],
    },
    {
        "id": "tn-kmut",
        "level": "state",
        "state": "Tamil Nadu",
        "category": "woman",
        "official_url": "https://kmut.tn.gov.in",
        "source": "Government of Tamil Nadu (kmut.tn.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "Kalaignar Magalir Urimai Thittam (KMUT)",
            "ta": "கலைஞர் மகளிர் உரிமைத் திட்டம் (KMUT)",
            "hi": "कलैगनार मगलिर उरिमाई थिट्टम (तमिलनाडु महिला अधिकार योजना)",
        },
        "target_audience": {
            "en": "Eligible Women Heads of Households in Tamil Nadu",
            "ta": "தமிழ்நாட்டில் உள்ள தகுதியான குடும்பத் தலைவிகள்",
            "hi": "तमिलनाडु में पात्र महिला परिवार मुखिया",
        },
        "benefit_summary": {
            "en": "₹1,000 monthly financial assistance credited directly via DBT to eligible women heads of families.",
            "ta": "தகுதியுள்ள குடும்பத் தலைவிகளுக்கு மாதம் ₹1,000 உரிமைத் தொகை நேரடியாக வங்கிக் கணக்கில்.",
            "hi": "पात्र महिला परिवार मुखियाओं के बैंक खाते में प्रति माह ₹1,000 की सीधी वित्तीय सहायता।",
        },
        "about": {
            "en": "Kalaignar Magalir Urimai Thittam recognizes the unpaid domestic labor of women managing households in Tamil Nadu by providing recurring monthly financial support.",
            "ta": "குடும்பத்தை நிர்வகிக்கும் பெண்களின் உழைப்பைப் போற்றும் வகையில் தமிழ்நாடு அரசால் வழங்கப்படும் மாதாந்திர மகளிர் உரிமைத் தொகைத் திட்டம்.",
            "hi": "तमिलनाडु में घर संभालने वाली महिलाओं के श्रम को सम्मान देने और आर्थिक स्वतंत्रता के लिए मासिक सहायता प्रदान करने वाली राज्य योजना।",
        },
        "benefits_list": {
            "en": [
                "₹1,000 per month (₹12,000 per year) recurring assistance.",
                "Direct Benefit Transfer to Aadhaar-seeded bank account.",
                "Supports household autonomy and financial security.",
            ],
            "ta": [
                "மாதம் ₹1,000 (ஆண்டுக்கு ₹12,000) உரிமைத் தொகை.",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்கில் நேரடி வரவு.",
                "பெண்களின் பொருளாதாரத் தற்சார்பை வலுப்படுத்துகிறது.",
            ],
            "hi": [
                "प्रति माह ₹1,000 (प्रति वर्ष ₹12,000) की नियमित सहायता।",
                "आधार से जुड़े बैंक खाते में सीधा लाभ अंतरण।",
                "महिलाओं की आर्थिक सुरक्षा और स्वायत्तता को बढ़ावा।",
            ],
        },
        "documents": {
            "en": [
                "Smart Ration Card (Family Card) of Tamil Nadu",
                "Aadhaar Card",
                "Aadhaar-linked Bank Account Passbook",
                "Electricity Consumer Number (as required by guidelines)",
            ],
            "ta": [
                "தமிழ்நாடு குடும்ப அட்டை (Smart Ration Card)",
                "ஆதார் அட்டை",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்குப் புத்தகம்",
                "மின் இணைப்பு எண்",
            ],
            "hi": [
                "तमिलनाडु स्मार्ट राशन कार्ड (परिवार कार्ड)",
                "आधार कार्ड",
                "आधार से जुड़ा बैंक पासबुक",
                "बिजली उपभोक्ता संख्या",
            ],
        },
        "steps": {
            "en": [
                "Check status or updates on kmut.tn.gov.in or visit your nearest e-Sevai / Taluk office.",
                "Ensure your Smart Ration Card designates the woman head of the family.",
                "Verify Aadhaar-bank seeding and apply during notified registration/appeal camps.",
                "For assistance, call the Tamil Nadu helpline 14417.",
            ],
            "ta": [
                "kmut.tn.gov.in தளத்தில் நிலை அறியவும் அல்லது அருகிலுள்ள இ-சேவை / வட்டாட்சியர் அலுவலகத்தை அணுகவும்.",
                "குடும்ப அட்டையில் குடும்பத் தலைவி பெயர் சரியாக உள்ளதை உறுதி செய்யவும்.",
                "ஆதார்-வங்கி இணைப்பைச் சரிபார்த்து முகாம்கள்/இ-சேவை வழியாக விண்ணப்பிக்கவும்.",
                "உதவிக்கு 14417 என்ற கட்டணமில்லா எண்ணைத் தொடர்பு கொள்ளலாம்.",
            ],
            "hi": [
                "kmut.tn.gov.in पर स्थिति देखें या नजदीकी ई-सेवा / तालुका कार्यालय जाएं।",
                "सुनिश्चित करें कि स्मार्ट राशन कार्ड में महिला परिवार की मुखिया के रूप में दर्ज है।",
                "आधार-बैंक लिंकिंग सत्यापित करें और अधिसूचित शिविरों के माध्यम से आवेदन करें।",
                "सहायता के लिए तमिलनाडु हेल्पलाइन 14417 पर कॉल करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "state",
                "op": "eq",
                "value": "Tamil Nadu",
                "label": {
                    "en": "Permanent resident of Tamil Nadu",
                    "ta": "தமிழ்நாட்டில் வசிப்பவர்",
                    "hi": "तमिलनाडु का स्थायी निवासी",
                },
            },
            {
                "field": "gender",
                "op": "eq",
                "value": "female",
                "label": {
                    "en": "Applicant is a woman",
                    "ta": "விண்ணப்பதாரர் ஒரு பெண்",
                    "hi": "आवेदक एक महिला है",
                },
            },
            {
                "field": "age",
                "op": "gte",
                "value": 21,
                "label": {
                    "en": "Applicant has completed 21 years of age",
                    "ta": "விண்ணப்பதாரர் 21 வயது பூர்த்தி அடைந்தவர்",
                    "hi": "आवेदक की आयु 21 वर्ष या उससे अधिक है",
                },
            },
            {
                "field": "annual_family_income",
                "op": "eq",
                "value": "below_2_5_lakh",
                "label": {
                    "en": "Annual family income does not exceed ₹2,50,000",
                    "ta": "குடும்ப ஆண்டு வருமானம் ₹2,50,000-க்கு மிகாமல் உள்ளது",
                    "hi": "वार्षिक पारिवारिक आय ₹2,50,000 से अधिक नहीं है",
                },
            },
        ],
        "exclusion_conditions": [
            {
                "field": "is_income_tax_payer",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Excluded if household has income tax payers",
                    "ta": "குடும்பத்தில் வருமான வரி செலுத்துவோர் இருந்தால் தகுதியற்றவர்",
                    "hi": "यदि परिवार में कोई आयकर दाता है तो अपात्र",
                },
            },
            {
                "field": "is_govt_employee",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Excluded if household has government/PSU employees or pensioners",
                    "ta": "குடும்பத்தில் அரசு/பொதுத்துறை ஊழியர்கள் இருந்தால் தகுதியற்றவர்",
                    "hi": "यदि परिवार में सरकारी/पीएसयू कर्मचारी या पेंशनभोगी हैं तो अपात्र",
                },
            },
        ],
        "required_fields": ["state", "gender", "age", "annual_family_income", "is_income_tax_payer", "is_govt_employee"],
    },
    {
        "id": "tn-pudhumai-penn",
        "level": "state",
        "state": "Tamil Nadu",
        "category": "student",
        "official_url": "https://tnsocialwelfare.tn.gov.in",
        "source": "Department of Social Welfare & Women Empowerment, TN (tnsocialwelfare.tn.gov.in)",
        "last_verified": "2026-12-13",
        "verified": True,
        "name": {
            "en": "Pudhumai Penn Scheme (Moovalur Ramamirtham Ammaiyar Higher Education Assurance)",
            "ta": "புதுமைப் பெண் திட்டம் (மூவலூர் ராமாமிர்தம் அம்மையார் உயர்கல்வி உறுதித் திட்டம்)",
            "hi": "पुधुमई पेन योजना (तमिलनाडु छात्रा उच्च शिक्षा सहायता)",
        },
        "target_audience": {
            "en": "Girl Students in Tamil Nadu pursuing Higher Education",
            "ta": "உயர்கல்வி பயிலும் தமிழ்நாடு மாணவிகள்",
            "hi": "उच्च शिक्षा प्राप्त कर रही तमिलनाडु की छात्राएं",
        },
        "benefit_summary": {
            "en": "₹1,000 per month directly to bank account until completion of first UG/diploma/ITI course (no income limit).",
            "ta": "பட்டப்படிப்பு/டிப்ளமோ/ITI முடியும் வரை மாதம் ₹1,000 உதவித்தொகை (வருமான வரம்பு இல்லை).",
            "hi": "स्नातक/डिप्लोमा/आईटीआई पूरा होने तक प्रति माह ₹1,000 सीधे बैंक खाते में (कोई आय सीमा नहीं)।",
        },
        "about": {
            "en": "Launched by the Government of Tamil Nadu to encourage higher education enrollment among girls who studied from Class 6 to 12 in Government or Government-aided schools in Tamil Nadu.",
            "ta": "தமிழ்நாடு அரசு மற்றும் அரசு உதவி பெறும் பள்ளிகளில் 6 முதல் 12-ஆம் வகுப்பு வரை படித்த மாணவிகள் உயர்கல்வி கற்க ஊக்குவிக்கும் தமிழ்நாடு அரசுத் திட்டம்.",
            "hi": "तमिलनाडु के सरकारी या सरकारी सहायता प्राप्त स्कूलों में कक्षा 6 से 12 तक पढ़ी छात्राओं को उच्च शिक्षा के लिए प्रोत्साहित करने वाली योजना।",
        },
        "benefits_list": {
            "en": [
                "₹1,000 per month (₹12,000/year) via Direct Benefit Transfer.",
                "No family income ceiling.",
                "Can be availed alongside other scholarships and by multiple girls in one family.",
            ],
            "ta": [
                "மாதம் ₹1,000 (ஆண்டுக்கு ₹12,000) நேரடி வங்கிக் கணக்கில்.",
                "குடும்ப வருமான உச்சவரம்பு கிடையாது.",
                "பிற கல்வி உதவித்தொகைகளுடனும் சேர்த்துப் பெறலாம்.",
            ],
            "hi": [
                "डीबीटी के माध्यम से प्रति माह ₹1,000 (₹12,000/वर्ष)।",
                "कोई पारिवारिक आय सीमा नहीं।",
                "अन्य छात्रवृत्ति के साथ भी लाभ उठाया जा सकता है।",
            ],
        },
        "documents": {
            "en": [
                "Aadhaar Card",
                "School Transfer Certificate & Mark sheets (Class 6 to 12 in TN Govt/aided school)",
                "College Admission Proof / Student ID Card",
                "Aadhaar-seeded Bank Account Passbook",
            ],
            "ta": [
                "ஆதார் அட்டை",
                "6 முதல் 12-ஆம் வகுப்பு வரை தமிழ்நாடு அரசு/உதவி பெறும் பள்ளியில் படித்த சான்று & மதிப்பெண் பட்டியல்",
                "கல்லூரி சேர்க்கைச் சான்று / மாணவி அடையாள அட்டை",
                "ஆதாருடன் இணைக்கப்பட்ட வங்கிக் கணக்குப் புத்தகம்",
            ],
            "hi": [
                "आधार कार्ड",
                "तमिलनाडु सरकारी/सहायता प्राप्त स्कूल से कक्षा 6 से 12 का टीसी और अंकतालिका",
                "कॉलेज प्रवेश प्रमाण / छात्र आईडी कार्ड",
                "आधार से जुड़ा बैंक खाता पासबुक",
            ],
        },
        "steps": {
            "en": [
                "Inform your college/institution nodal officer during admission.",
                "Submit Class 6–12 school details and Aadhaar-seeded bank details through the college UMIS / Penkalvi portal.",
                "Track verification and monthly DBT credit via your institution or tnsocialwelfare.tn.gov.in.",
            ],
            "ta": [
                "கல்லூரி சேர்க்கையின் போது உங்கள் கல்லூரி ஒருங்கிணைப்பாளரைத் தொடர்பு கொள்ளவும்.",
                "6–12 பள்ளி விவரங்கள் மற்றும் ஆதாருடன் இணைக்கப்பட்ட வங்கி விவரங்களை UMIS / பெண்கல்வி தளம் மூலம் சமர்ப்பிக்கவும்.",
                "உங்கள் கல்லூரி அல்லது tnsocialwelfare.tn.gov.in மூலம் சரிபார்ப்பு நிலையை அறியவும்.",
            ],
            "hi": [
                "प्रवेश के समय अपने कॉलेज के नोडल अधिकारी से संपर्क करें।",
                "कॉलेज UMIS / पेनकल्वी पोर्टल के माध्यम से कक्षा 6-12 और आधार-सीडेड बैंक विवरण जमा करें।",
                "अपने संस्थान या tnsocialwelfare.tn.gov.in के माध्यम से सत्यापन स्थिति ट्रैक करें।",
            ],
        },
        "eligibility_conditions": [
            {
                "field": "state",
                "op": "eq",
                "value": "Tamil Nadu",
                "label": {
                    "en": "Resident of Tamil Nadu",
                    "ta": "தமிழ்நாட்டில் வசிப்பவர்",
                    "hi": "तमिलनाडु का निवासी",
                },
            },
            {
                "field": "gender",
                "op": "eq",
                "value": "female",
                "label": {
                    "en": "Applicant is a girl student",
                    "ta": "விண்ணப்பதாரர் ஒரு மாணவி",
                    "hi": "आवेदक एक छात्रा है",
                },
            },
            {
                "field": "studied_tn_govt_school",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Studied Class 6–12 in a TN Government or Government-aided school",
                    "ta": "6 முதல் 12-ஆம் வகுப்பு வரை தமிழ்நாடு அரசு / அரசு உதவி பெறும் பள்ளியில் படித்தவர்",
                    "hi": "तमिलनाडु के सरकारी या सहायता प्राप्त स्कूल में कक्षा 6-12 तक अध्ययन किया हो",
                },
            },
            {
                "field": "enrolled_higher_education",
                "op": "eq",
                "value": "yes",
                "label": {
                    "en": "Enrolled in regular UG degree, diploma, ITI, or professional course",
                    "ta": "முதல் பட்டப்படிப்பு / டிப்ளமோ / ITI-ல் பயின்று வருகிறார்",
                    "hi": "नियमित स्नातक, डिप्लोमा, आईटीआई या व्यावसायिक पाठ्यक्रम में नामांकित",
                },
            },
        ],
        "exclusion_conditions": [],
        "required_fields": ["state", "gender", "studied_tn_govt_school", "enrolled_higher_education"],
    },
]
