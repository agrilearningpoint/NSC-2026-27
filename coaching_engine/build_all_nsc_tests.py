#!/usr/bin/env python3
"""
NSC 2026-27 Trainee Agriculture — Complete 59-Day Bilingual Test & HTML CBT Builder
Generates ALL 178 Bilingual (EN + Hindi) Test JSONs + 178 Interactive Offline HTML CBTs:
  - Phase 1 (Days 1-30): 90 tests (test1 25Q, test2 20Q, test3 30Q) = 2,250 Qs
  - Phase 2 (Days 31-40): 30 tests (pyq1 70Q, pyq2 50Q, rapid3 30Q) = 1,500 Qs
  - Phase 3 (Days 41-50): 40 tests (sec1 70Q, boost2 25Q, sec3 30Q, mix4 25Q) = 1,500 Qs
  - Phase 4 (Days 51-59): 18 Full Mocks (mock1 100Q, mock2 100Q: 70 Part I + 30 Part II) = 1,800 Qs
  TOTAL = 178 JSONs + 178 HTML CBTs (7,050 Questions, +1 / -0.25 Official NSC Marking)
"""

import json
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "coaching_engine"))
from nsc_html_cbt_generator import generate_nsc_cbt_html


def q_obj(sec: str, qe: str, qh: str, oe: List[str], oh: List[str], a: int, ee: str, eh: str) -> Dict:
    return {
        "sec": sec,
        "qe": qe[:280],
        "qh": qh[:280],
        "oe": [x[:95] for x in oe],
        "oh": [x[:95] for x in oh],
        "a": int(a),
        "ee": ee[:190],
        "eh": eh[:190],
    }


def build_part1_bank() -> Dict[str, List[Dict]]:
    """Curated + structured NSC Part I (Agriculture & Seed Science) bilingual question bank."""
    bank: Dict[str, List[Dict]] = {k: [] for k in [
        "seed", "agronomy", "soil", "gpb", "physio", "patho", "ento", "hort", "econ_ext_eng"
    ]}

    # --- 1. SEED SCIENCE (HEAVIEST NSC WEIGHTAGE) ---
    seed_classes = [
        ("Breeder Seed", "प्रजनक बीज", "Golden Yellow", "सुनहरा पीला", "100% genetic purity; produced by originating plant breeder/ICAR institute."),
        ("Foundation Seed", "आधार बीज", "White", "सफेद", "Progeny of Breeder seed; certified by State Seed Certification Agency (SSCA)."),
        ("Registered Seed", "पंजीकृत बीज", "Purple", "बैंगनी", "Intermediate class between Foundation and Certified seed (generally omitted in India)."),
        ("Certified Seed", "प्रमाणित बीज", "Azure Blue", "आसमानी नीला", "Commercial seed distributed to farmers; progeny of Foundation seed."),
        ("Truthfully Labeled (TL) Seed", "सत्य लेबल वाला बीज", "Opal Green", "ओपल हरा", "Voluntary quality label; producer guarantees purity and germination standards."),
        ("Nucleus Seed", "केंद्रक बीज", "No Official Tag", "कोई आधिकारिक टैग नहीं", "Initial genetically 100% pure seed maintained directly by the originating breeder."),
    ]
    all_tags_e = ["Golden Yellow", "White", "Azure Blue", "Opal Green", "Purple", "No Official Tag"]
    all_tags_h = ["सुनहरा पीला", "सफेद", "आसमानी नीला", "ओपल हरा", "बैंगनी", "कोई आधिकारिक टैग नहीं"]
    for idx, (cls_e, cls_h, tag_e, tag_h, desc) in enumerate(seed_classes):
        wrong_idx = [i for i in range(len(all_tags_e)) if all_tags_e[i] != tag_e][:3]
        opts_e = [tag_e] + [all_tags_e[i] for i in wrong_idx]
        opts_h = [tag_h] + [all_tags_h[i] for i in wrong_idx]
        pos = idx % 4
        opts_e[0], opts_e[pos] = opts_e[pos], opts_e[0]
        opts_h[0], opts_h[pos] = opts_h[pos], opts_h[0]
        bank["seed"].append(q_obj(
            "Part I · Seed Science",
            f"What is the official tag color prescribed under Indian Seed Certification for {cls_e}?",
            f"भारतीय बीज प्रमाणीकरण के अंतर्गत {cls_h} के लिए निर्धारित आधिकारिक टैग का रंग क्या है?",
            opts_e, opts_h, pos, desc, f"{cls_h} का आधिकारिक टैग रंग {tag_h} होता है।"
        ))

    # IMSCS Minimum Germination & Isolation Distance facts
    imscs_crops = [
        ("Wheat", "गेहूँ", "85%", "3 m", "3 m", "98%"),
        ("Paddy (Rice)", "धान (चावल)", "80%", "3 m", "3 m", "98%"),
        ("Maize (OPV)", "मक्का (ओपीवी)", "90%", "400 m", "200 m", "98%"),
        ("Maize (Hybrid)", "संकर मक्का", "90%", "400 m", "200 m", "98%"),
        ("Sorghum (Hybrid)", "संकर ज्वार", "75%", "300 m", "200 m", "98%"),
        ("Pearl Millet (Hybrid)", "संकर बाजरा", "75%", "1000 m", "200 m", "98%"),
        ("Chickpea (Gram)", "चना", "85%", "10 m", "5 m", "98%"),
        ("Pigeonpea (Arhar)", "अरहर", "75%", "250 m", "100 m", "98%"),
        ("Soybean", "सोयाबीन", "70%", "3 m", "3 m", "98%"),
        ("Groundnut", "मूँगफली", "70%", "3 m", "3 m", "96%"),
        ("Mustard / Rapeseed", "सरसों / राई", "85%", "100 m", "50 m", "97%"),
        ("Cotton (Variety)", "कपास (किस्म)", "65%", "50 m", "30 m", "98%"),
        ("Cotton (Hybrid)", "संकर कपास", "75%", "50 m", "30 m", "98%"),
        ("Okra (Bhindi)", "भिंडी", "65%", "400 m", "200 m", "99%"),
        ("Tomato", "टमाटर", "70%", "50 m", "25 m", "98%"),
        ("Onion", "प्याज", "70%", "1000 m", "500 m", "98%"),
        ("Brinjal", "बैंगन", "70%", "200 m", "100 m", "98%"),
        ("Chilli", "मिर्च", "60%", "400 m", "200 m", "98%"),
        ("Pea", "मटर", "75%", "10 m", "5 m", "98%"),
        ("Sunflower (Hybrid)", "संकर सूरजमुखी", "70%", "600 m", "400 m", "98%"),
        ("Castor", "अरंडी", "70%", "600 m", "300 m", "98%"),
        ("Jute", "जूट", "80%", "50 m", "30 m", "97%"),
        ("Berseem", "बरसीम", "80%", "400 m", "100 m", "98%"),
        ("Carrot", "गाजर", "60%", "1000 m", "800 m", "95%"),
        ("Cauliflower", "फूलगोभी", "65%", "1600 m", "1000 m", "98%"),
        ("Cabbage", "पत्तागोभी", "70%", "1600 m", "1000 m", "98%"),
    ]
    germ_pool = ["60%", "65%", "70%", "75%", "80%", "85%", "90%"]
    iso_pool = ["3 m", "10 m", "50 m", "100 m", "200 m", "250 m", "300 m", "400 m", "600 m", "1000 m", "1600 m"]
    for i, (ce, ch, g, iso_f, iso_c, pur) in enumerate(imscs_crops):
        wrongs = [x for x in germ_pool if x != g][:3]
        oe = [g] + wrongs
        pos = i % 4
        oe[0], oe[pos] = oe[pos], oe[0]
        bank["seed"].append(q_obj(
            "Part I · Seed Science",
            f"What is the IMSCS minimum germination percentage required for certified seed of {ce}?",
            f"{ch} के प्रमाणित बीज के लिए IMSCS द्वारा निर्धारित न्यूनतम अंकुरण प्रतिशत कितना है?",
            oe, oe, pos,
            f"Under IMSCS, certified {ce} seed requires at least {g} germination and {pur} physical purity.",
            f"IMSCS के अनुसार प्रमाणित {ch} बीज के लिए न्यूनतम {g} अंकुरण और {pur} भौतिक शुद्धता आवश्यक है।"
        ))
        w_iso = [x for x in iso_pool if x != iso_f][:3]
        oi = [iso_f] + w_iso
        pos2 = (i + 1) % 4
        oi[0], oi[pos2] = oi[pos2], oi[0]
        bank["seed"].append(q_obj(
            "Part I · Seed Science",
            f"What is the minimum isolation distance for Foundation Seed production of {ce}?",
            f"{ch} के आधार बीज (Foundation Seed) उत्पादन के लिए न्यूनतम पृथक्करण दूरी कितनी है?",
            oi, oi, pos2,
            f"IMSCS prescribes {iso_f} isolation for Foundation seed and {iso_c} for Certified seed of {ce}.",
            f"{ch} में आधार बीज के लिए {iso_f} और प्रमाणित बीज के लिए {iso_c} पृथक्करण दूरी निर्धारित है।"
        ))

    core_seed_qs = [
        ("The Seeds Act in India was enacted in 1966 and came into force nationwide on:", "भारत में बीज अधिनियम 1966 पारित हुआ और देशभर में कब लागू हुआ?",
         ["2 October 1969", "29 December 1966", "15 August 1968", "1 January 1970"],
         ["2 अक्टूबर 1969", "29 दिसंबर 1966", "15 अगस्त 1968", "1 जनवरी 1970"], 0,
         "The Seeds Act was passed on 29 Dec 1966, Seeds Rules framed in 1968, and enforced from 2 Oct 1969.",
         "बीज अधिनियम 29 दिसंबर 1966 को पारित हुआ और 2 अक्टूबर 1969 से पूरे देश में लागू हुआ।"),
        ("National Seeds Corporation (NSC) was established in which year?", "राष्ट्रीय बीज निगम (NSC) की स्थापना किस वर्ष हुई थी?",
         ["1961", "1963", "1966", "1969"], ["1961", "1963", "1966", "1969"], 1,
         "National Seeds Corporation (NSC) was established on 7 March 1963 under the Ministry of Agriculture.",
         "राष्ट्रीय बीज निगम (NSC) की स्थापना 7 मार्च 1963 को कृषि मंत्रालय के अंतर्गत हुई थी।"),
        ("In the Topographical Tetrazolium (TZ) test, viable embryo cells stain red due to which enzyme?", "टेट्राजोलियम (TZ) परीक्षण में जीवित भ्रूण कोशिकाएं किस एंजाइम के कारण लाल रंग की होती हैं?",
         ["Catalase", "Dehydrogenase", "Peroxidase", "Nitrate reductase"],
         ["कैटालेज", "डिहाइड्रोजनेज", "परॉक्सीडेज", "नाइट्रेट रिडक्टेज"], 1,
         "Respiratory dehydrogenase reduces colourless TTC (2,3,5-triphenyl tetrazolium chloride) into red formazan.",
         "श्वसन डिहाइड्रोजनेज एंजाइम रंगहीन TTC को लाल रंग के फॉर्मैजान में परिवर्तित करता है।"),
        ("Grow-Out Test (GOT) is conducted by seed testing agencies primarily to verify:", "बीज परीक्षण एजेंसियों द्वारा ग्रो-आउट टेस्ट (GOT) मुख्यतः किसकी जाँच के लिए किया जाता है?",
         ["Physical purity", "Genetic purity", "Moisture content", "Seed vigour"],
         ["भौतिक शुद्धता", "आनुवंशिक शुद्धता", "नमी की मात्रा", "बीज ओज"], 1,
         "GOT confirms genetic purity of hybrid seeds (especially cotton, castor, musk melon, brinjal).",
         "GOT संकर बीजों (कपास, अरंडी, बैंगन आदि) की आनुवंशिक शुद्धता की पुष्टि करता है।"),
        ("How many pure seeds form the standard ISTA working sample for a germination test?", "अंकुरण परीक्षण के लिए ISTA द्वारा निर्धारित मानक कार्यकारी नमूने में कितने शुद्ध बीज होते हैं?",
         ["100 seeds", "200 seeds", "400 seeds", "1,000 seeds"],
         ["100 बीज", "200 बीज", "400 बीज", "1,000 बीज"], 2,
         "ISTA requires 400 pure seeds planted in 4 replicates of 100 seeds each.",
         "ISTA मानक के अनुसार 100-100 बीजों की 4 पुनरावृत्तियों में कुल 400 शुद्ध बीज लिए जाते हैं।"),
        ("Which monocot crop is a notable exception exhibiting epigeal germination?", "कौन सी एकबीजपत्री फसल अपवाद स्वरूप भूम्युपरिक (Epigeal) अंकुरण दर्शाती है?",
         ["Maize", "Wheat", "Onion", "Sorghum"], ["मक्का", "गेहूँ", "प्याज", "ज्वार"], 2,
         "Unlike most monocots (hypogeal), onion shows epigeal germination with a looped cotyledon.",
         "अधिकांश एकबीजपत्री फसलों के विपरीत प्याज में भूम्युपरिक (Epigeal) अंकुरण होता है।"),
        ("According to Harrington's Thumb Rule, seed storage life doubles for every temperature drop of:", "हैरिंगटन के नियम के अनुसार, तापमान में कितनी कमी करने पर बीज का भंडारण जीवन दोगुना हो जाता है?",
         ["2°C", "5°C", "10°C", "15°C"], ["2°C", "5°C", "10°C", "15°C"], 1,
         "Every 5°C drop (0–50°C) or 1% moisture drop (5–14%) doubles seed longevity.",
         "प्रत्येक 5°C तापमान कमी या 1% नमी कमी से बीज का भंडारण जीवन दोगुना हो जाता है।"),
        ("Which seed class is known as the 'Mother Seed' because it initiates certified seed multiplication?", "किस बीज वर्ग को 'मदर सीड' (मातृ बीज) कहा जाता है?",
         ["Nucleus seed", "Foundation seed", "Certified seed", "Truthfully labeled seed"],
         ["केंद्रक बीज", "आधार बीज", "प्रमाणित बीज", "सत्य लेबल बीज"], 1,
         "Foundation seed (white tag) is called Mother Seed as it is the direct source for Certified seed.",
         "आधार बीज (सफेद टैग) को मातृ बीज कहा जाता है क्योंकि इसी से प्रमाणित बीज बनता है।"),
        ("Which seed storage category includes mango, litchi, jackfruit, rubber, and tea?", "आम, लीची, कटहल, रबर और चाय के बीज किस भंडारण वर्ग में आते हैं?",
         ["Orthodox seeds", "Recalcitrant seeds", "Intermediate seeds", "Macrobiotic seeds"],
         ["ऑर्थोडॉक्स बीज", "रिकैल्सिट्रेंट बीज", "मध्यवर्ती बीज", "दीर्घजीवी बीज"], 1,
         "Recalcitrant seeds are desiccation-sensitive and lose viability if dried below 20–35% moisture.",
         "रिकैल्सिट्रेंट बीज सूखने के प्रति संवेदनशील होते हैं और 20–35% से कम नमी पर नष्ट हो जाते हैं।"),
        ("The Seed Control Order declaring seed as an essential commodity was issued in:", "बीज को आवश्यक वस्तु घोषित करने वाला बीज नियंत्रण आदेश किस वर्ष जारी किया गया?",
         ["1966", "1974", "1983", "2001"], ["1966", "1974", "1983", "2001"], 2,
         "Seed Control Order 1983 was issued under the Essential Commodities Act 1955.",
         "बीज नियंत्रण आदेश 1983, आवश्यक वस्तु अधिनियम 1955 के अंतर्गत जारी किया गया था।"),
        ("Protection of Plant Varieties and Farmers' Rights (PPV&FR) Act was enacted in:", "पौध किस्म और कृषक अधिकार संरक्षण (PPV&FR) अधिनियम किस वर्ष पारित हुआ?",
         ["1995", "2001", "2004", "2008"], ["1995", "2001", "2004", "2008"], 1,
         "PPV&FR Act was enacted in 2001 to protect breeders' and farmers' rights over plant varieties.",
         "PPV&FR अधिनियम वर्ष 2001 में पौध किस्मों और किसानों के अधिकारों की सुरक्षा हेतु पारित हुआ।"),
        ("Which machine separates seeds primarily based on differences in specific gravity (density)?", "कौन सी मशीन मुख्यतः विशिष्ट गुरुत्व (घनत्व) के अंतर के आधार पर बीजों को अलग करती है?",
         ["Air-screen cleaner", "Specific gravity separator", "Spiral separator", "Indented cylinder"],
         ["एयर-स्क्रीन क्लीनर", "स्पेसिफिक ग्रेविटी सेपरेटर", "स्पाइरल सेपरेटर", "इंडेंटेड सिलेंडर"], 1,
         "Gravity separator separates same-sized seeds differing in density (e.g., insect-damaged vs filled).",
         "स्पेसिफिक ग्रेविटी सेपरेटर समान आकार लेकिन भिन्न घनत्व वाले बीजों को अलग करता है।"),
        ("Which seed vigour test exposes seeds to 40–45°C and ~100% RH for 48–72 hours?", "कौन सा बीज ओज परीक्षण बीजों को 48–72 घंटे तक 40–45°C और ~100% आर्द्रता में रखता है?",
         ["Cold test", "Accelerated ageing test", "Brick gravel test", "Electrical conductivity test"],
         ["कोल्ड टेस्ट", "त्वरित जरावस्था परीक्षण", "ब्रिक ग्रेवल टेस्ट", "विद्युत चालकता परीक्षण"], 1,
         "Accelerated Ageing (AA) test predicts relative storability and carryover potential of seed lots.",
         "त्वरित जरावस्था (AA) परीक्षण बीज लॉट की सापेक्ष भंडारण क्षमता का पूर्वानुमान लगाता है।"),
        ("What is the standard validity period of a certified seed lot tag from the date of test?", "परीक्षण की तिथि से प्रमाणित बीज लॉट टैग की मानक वैधता अवधि कितनी होती है?",
         ["3 months", "6 months", "9 months", "18 months"],
         ["3 माह", "6 माह", "9 माह", "18 माह"], 2,
         "Initial certification validity is 9 months, extendable by 6 months after re-testing.",
         "प्रारंभिक प्रमाणन वैधता 9 माह होती है जिसे पुनः परीक्षण पर 6 माह बढ़ाया जा सकता है।"),
        ("Which chemical at 0.2% concentration is widely used by ISTA to break grass seed dormancy?", "घास के बीजों की सुषुप्तावस्था तोड़ने हेतु ISTA द्वारा 0.2% सांद्रता में कौन सा रसायन उपयोग होता है?",
         ["Potassium nitrate (KNO3)", "Sodium chloride (NaCl)", "Copper sulphate", "Calcium hydroxide"],
         ["पोटेशियम नाइट्रेट (KNO3)", "सोडियम क्लोराइड (NaCl)", "कॉपर सल्फेट", "कैल्शियम हाइड्रॉक्साइड"], 0,
         "0.2% KNO3 moistening solution is the standard ISTA dormancy-breaking agent for grasses.",
         "0.2% KNO3 घोल घास व धान्य बीजों की सुषुप्तावस्था तोड़ने का मानक ISTA रसायन है।"),
        ("In a seed lot with 96% physical purity and 85% germination, what is the Real Value (%)?", "यदि किसी बीज लॉट की भौतिक शुद्धता 96% और अंकुरण 85% है, तो उसका वास्तविक मान (Real Value %) क्या होगा?",
         ["79.4%", "81.6%", "84.2%", "90.5%"], ["79.4%", "81.6%", "84.2%", "90.5%"], 1,
         "Real Value = (Purity % × Germination %) / 100 = (96 × 85) / 100 = 81.6%.",
         "वास्तविक मान = (शुद्धता % × अंकुरण %) / 100 = (96 × 85) / 100 = 81.6%।"),
        ("High electrical conductivity (EC) of seed leachate in soybean indicates:", "सोयाबीन के बीज स्राव (leachate) में उच्च विद्युत चालकता (EC) क्या दर्शाती है?",
         ["High seed vigour", "Low seed vigour", "High genetic purity", "Physical dormancy"],
         ["उच्च बीज ओज", "निम्न बीज ओज", "उच्च आनुवंशिक शुद्धता", "भौतिक सुषुप्तावस्था"], 1,
         "Aged seeds with damaged cell membranes leak electrolytes, resulting in high EC and low vigour.",
         "क्षतिग्रस्त झिल्ली वाले पुराने बीज अधिक आयन छोड़ते हैं जिससे उच्च EC और निम्न ओज दिखता है।"),
        ("Which hormone synthesized by the cereal embryo stimulates alpha-amylase in the aleurone layer?", "अनाज के भ्रूण द्वारा निर्मित कौन सा हार्मोन एल्यूरॉन परत में अल्फा-एमाइलेज को प्रेरित करता है?",
         ["Abscisic acid (ABA)", "Gibberellic acid (GA3)", "Auxin (IAA)", "Cytokinin"],
         ["एब्सिसिक अम्ल (ABA)", "जिबरेलिक अम्ल (GA3)", "ऑक्सिन (IAA)", "साइटोकाइनिन"], 1,
         "GA3 diffuses from embryo to aleurone layer to induce de novo alpha-amylase synthesis.",
         "GA3 भ्रूण से एल्यूरॉन परत तक पहुँचकर अल्फा-एमाइलेज के संश्लेषण को प्रेरित करता है।"),
        ("The International Seed Testing Association (ISTA) headquarters is located in:", "अंतर्राष्ट्रीय बीज परीक्षण संघ (ISTA) का मुख्यालय कहाँ स्थित है?",
         ["Rome, Italy", "Bassersdorf, Switzerland", "Geneva, Switzerland", "Paris, France"],
         ["रोम, इटली", "बासेर्सडोर्फ, स्विट्जरलैंड", "जिनेवा, स्विट्जरलैंड", "पेरिस, फ्रांस"], 1,
         "ISTA (founded 1924) has its secretariat at Bassersdorf (Zurich), Switzerland.",
         "ISTA (स्थापना 1924) का मुख्यालय बासेर्सडोर्फ (ज्यूरिख), स्विट्जरलैंड में है।"),
        ("Black layer formation at the kernel base is the field indicator of physiological maturity in:", "दाने के आधार पर काली परत (Black layer) बनना किस फसल में कायिक परिपक्वता का सूचक है?",
         ["Wheat and barley", "Maize and sorghum", "Chickpea and lentil", "Mustard and sesame"],
         ["गेहूँ और जौ", "मक्का और ज्वार", "चना और मसूर", "सरसों और तिल"], 1,
         "Placental black layer formation marks maximum dry weight (PM) in maize and sorghum.",
         "मक्का और ज्वार में काली परत बनना अधिकतम शुष्क भार (कायिक परिपक्वता) का स्पष्ट संकेत है।"),
    ]
    for item in core_seed_qs:
        bank["seed"].append(q_obj("Part I · Seed Science", *item))

    # --- 2. AGRONOMY ---
    agronomy_qs = [
        ("If a farmer grows Rice (Kharif) and Wheat (Rabi) on the same 2 ha field, what is the Cropping Intensity?", "यदि किसान 2 हेक्टेयर खेत में खरीफ में धान और रबी में गेहूँ उगाता है, तो फसल सघनता कितनी होगी?",
         ["100%", "150%", "200%", "300%"], ["100%", "150%", "200%", "300%"], 2,
         "Cropping Intensity = (Gross Cropped Area / Net Sown Area) × 100 = (4 / 2) × 100 = 200%.",
         "फसल सघनता = (सकल बोया क्षेत्र / शुद्ध बोया क्षेत्र) × 100 = (4/2) × 100 = 200%।"),
        ("The dwarfing gene responsible for the Green Revolution in Mexican wheat varieties is:", "मैक्सिकन गेहूँ किस्मों में हरित क्रांति के लिए उत्तरदायी बौनापन जीन कौन सा है?",
         ["Dee-geo-woo-gen", "Norin-10", "Opaque-2", "Tift-23A"],
         ["डी-जियो-वू-जेन", "नोरिन-10", "ओपेक-2", "टिफ्ट-23ए"], 1,
         "Norin-10 (Rht1/Rht2) was utilized by Dr. Norman Borlaug to breed semi-dwarf wheat.",
         "डॉ. नॉर्मन बोरलॉग ने अर्ध-बौने गेहूँ के विकास हेतु नोरिन-10 जीन का उपयोग किया।"),
        ("Which critical growth stage of wheat is most sensitive to irrigation water stress?", "गेहूँ की कौन सी क्रांतिक अवस्था सिंचाई जल तनाव के प्रति सर्वाधिक संवेदनशील है?",
         ["Crown Root Initiation (CRI)", "Late tillering", "Flowering stage", "Dough stage"],
         ["शीर्ष जड़ बनना (CRI)", "देर से कल्ले फूटना", "पुष्पन अवस्था", "दूधिया अवस्था"], 0,
         "CRI stage occurs 21 days after sowing and is the single most critical irrigation stage in wheat.",
         "बुवाई के 21 दिन बाद आने वाली CRI अवस्था गेहूँ में सिंचाई की सबसे क्रांतिक अवस्था है।"),
        ("The dwarfing gene used to develop semi-dwarf high-yielding rice varieties like IR-8 is:", "IR-8 जैसी अर्ध-बौनी अधिक उपज वाली धान किस्मों में कौन सा बौनापन जीन प्रयुक्त हुआ?",
         ["Norin-10", "Dee-geo-woo-gen", "Kafir-60", "Rht-3"],
         ["नोरिन-10", "डी-जियो-वू-जेन", "काफिर-60", "Rht-3"], 1,
         "Dee-geo-woo-gen (sd1 gene) was crossed with Peta to produce miracle rice IR-8.",
         "डी-जियो-वू-जेन (sd1 जीन) और पेटा के संकरण से चमत्कारी धान IR-8 विकसित किया गया।"),
        ("Which herbicide is specifically recommended to control Phalaris minor in wheat?", "गेहूँ में गेहूँसा (Phalaris minor) के नियंत्रण हेतु कौन सा शाकनाशी अनुशंसित है?",
         ["Atrazine", "Sulfosulfuron", "Pendimethalin", "Butachlor"],
         ["एट्राजीन", "सल्फोसल्फ्यूरॉन", "पेंडीमेथालिन", "ब्यूटाक्लोर"], 1,
         "Sulfosulfuron (25 g a.i./ha) or Clodinafop controls isoproturon-resistant Phalaris minor.",
         "सल्फोसल्फ्यूरॉन या क्लोडिनाफॉप गेहूँ में फेलैरिस माइनर के प्रभावी नियंत्रण हेतु उपयोगी है।"),
        ("The System of Rice Intensification (SRI) was first developed in which country?", "धान सघनीकरण प्रणाली (SRI) का विकास सर्वप्रथम किस देश में हुआ था?",
         ["Philippines", "Madagascar", "Japan", "India"], ["फिलीपींस", "मेडागास्कर", "जापान", "भारत"], 1,
         "SRI was developed in Madagascar in the 1980s by Fr. Henri de Laulanie.",
         "SRI का विकास 1980 के दशक में मेडागास्कर में फादर हेनरी डी लौलानी द्वारा किया गया।"),
        ("Which crop is famous as the 'Camel Crop' due to its exceptional drought tolerance?", "असाधारण सूखा सहनशीलता के कारण किस फसल को 'ऊँट फसल' (Camel Crop) कहा जाता है?",
         ["Pearl millet", "Sorghum", "Finger millet", "Castor"], ["बाजरा", "ज्वार", "रागी", "अरंडी"], 1,
         "Sorghum (Sorghum bicolor) withstands prolonged drought via leaf rolling and waxy cuticle.",
         "ज्वार (Sorghum) पत्तियों के मुड़ने व मोमी परत के कारण अत्यधिक सूखा सहन कर लेता है।"),
        ("What is the recommended seed rate for normal timely-sown irrigated wheat per hectare?", "सामान्य समय पर बोए जाने वाले सिंचित गेहूँ की अनुशंसित बीज दर प्रति हेक्टेयर कितनी है?",
         ["60 kg/ha", "100 kg/ha", "150 kg/ha", "180 kg/ha"], ["60 किग्रा/हे.", "100 किग्रा/हे.", "150 किग्रा/हे.", "180 किग्रा/हे."], 1,
         "Timely sown irrigated wheat requires 100 kg/ha; late sown or zero-till uses 125 kg/ha.",
         "समय पर बोए गए सिंचित गेहूँ के लिए 100 किग्रा/हे. तथा देरी से बुवाई हेतु 125 किग्रा/हे. बीज दर है।"),
        ("Pegging (gynophore penetration into soil) is a unique reproductive feature of:", "पेगिंग (गाइनोफोर का मृदा में प्रवेश) किस फसल की विशिष्ट प्रजनन क्रिया है?",
         ["Soybean", "Groundnut", "Sesame", "Sunflower"], ["सोयाबीन", "मूँगफली", "तिल", "सूरजमुखी"], 1,
         "In groundnut, fertilized ovary elongates as a peg (gynophore) that enters soil to form pods.",
         "मूँगफली में निषेचित अंडाशय पेग बनकर मिट्टी के अंदर प्रवेश करता है और फली बनाता है।"),
        ("Which herbicide is a non-selective, systemic, foliage-applied weed killer?", "कौन सा शाकनाशी गैर-चयनात्मक, सर्वांगी (systemic) और पत्तियों पर प्रयुक्त होता है?",
         ["Glyphosate", "Paraquat", "Atrazine", "2,4-D"], ["ग्लाइफोसेट", "पैराक्वाट", "एट्राजीन", "2,4-D"], 0,
         "Glyphosate inhibits EPSPS enzyme systemically; Paraquat is a non-selective contact herbicide.",
         "ग्लाइफोसेट सर्वांगी गैर-चयनात्मक शाकनाशी है जबकि पैराक्वाट संपर्क शाकनाशी है।"),
        ("Zero tillage in India was popularized primarily in which cropping system?", "भारत में शून्य जुताई (Zero Tillage) मुख्यतः किस फसल प्रणाली में लोकप्रिय हुई?",
         ["Rice–Wheat", "Cotton–Wheat", "Maize–Potato", "Sugarcane–Ratoon"],
         ["धान–गेहूँ", "कपास–गेहूँ", "मक्का–आलू", "गन्ना–पेड़ी"], 0,
         "Zero-till wheat after rice saves time, fuel, and suppresses Phalaris minor in Indo-Gangetic Plains.",
         "धान के बाद शून्य जुताई गेहूँ से समय, ईंधन बचता है और गेहूँसा खरपतवार कम होता है।"),
        ("Puddling in transplanted rice is performed mainly to:", "रोपित धान में पडलिंग (कीचड़ करना) मुख्यतः किस उद्देश्य से किया जाता है?",
         ["Increase deep percolation", "Reduce percolation losses", "Increase soil aeration", "Promote tap root growth"],
         ["जल रिसाव बढ़ाना", "जल रिसाव हानि घटाना", "मृदा वातन बढ़ाना", "मूसला जड़ बढ़ाना"], 1,
         "Puddling destroys soil aggregates, forming a hardpan that minimizes percolation losses.",
         "पडलिंग मृदा कणों को तोड़कर अभेद्य परत बनाती है जिससे पानी का रिसाव कम होता है।"),
        ("The Land Equivalent Ratio (LER) greater than 1.0 in intercropping indicates:", "अंतरफसली खेती में 1.0 से अधिक भूमि समतुल्य अनुपात (LER) क्या दर्शाता है?",
         ["Yield disadvantage", "Yield advantage over sole crop", "Equal yield to monocrop", "Complete crop failure"],
         ["उपज हानि", "एकल फसल से अधिक उपज लाभ", "एकल फसल के बराबर उपज", "फसल विफलता"], 1,
         "LER > 1.0 signifies higher biological efficiency and yield advantage of intercropping.",
         "1.0 से अधिक LER अंतरफसली खेती में अधिक जैविक दक्षता व उपज लाभ को दर्शाता है।"),
        ("Which anti-transpirant acts as a stomata-closing chemical in dryland agriculture?", "शुष्क भूमि कृषि में कौन सा वाष्पोत्सर्जन-रोधी रंध्र बंद करने (stomata-closing) का कार्य करता है?",
         ["Kaolin", "Phenyl Mercuric Acetate (PMA)", "Mobileaf", "Silicon emulsion"],
         ["काओलिन", "फिनाइल मरक्यूरिक एसीटेट (PMA)", "मोबीलीफ", "सिलिकॉन इमल्शन"], 1,
         "PMA and ABA close stomata; Kaolin is a reflectant; Mobileaf is a film-forming antitranspirant.",
         "PMA और ABA रंध्र बंद करते हैं, जबकि काओलिन परावर्तक वाष्पोत्सर्जन-रोधी है।"),
        ("The scientific name of the parasitic weed 'Witchweed' attacking sorghum and maize is:", "ज्वार और मक्का पर आक्रमण करने वाले परजीवी खरपतवार 'विचवीड' का वैज्ञानिक नाम क्या है?",
         ["Orobanche", "Striga", "Cuscuta", "Loranthus"], ["ओरोबैंकी", "स्ट्राइगा", "कस्कुटा", "लोरैंथस"], 1,
         "Striga is a semi-root parasite of sorghum, maize, pearl millet, and sugarcane.",
         "स्ट्राइगा ज्वार, मक्का, बाजरा और गन्ने का अर्ध-जड़ परजीवी खरपतवार है।"),
        ("Drip irrigation achieves maximum water-use efficiency of approximately:", "टपक (ड्रिप) सिंचाई से लगभग कितनी अधिकतम जल उपयोग दक्षता प्राप्त होती है?",
         ["40–50%", "60–65%", "85–95%", "30–35%"], ["40–50%", "60–65%", "85–95%", "30–35%"], 2,
         "Drip irrigation delivers water directly to the root zone at 85–95% application efficiency.",
         "ड्रिप सिंचाई सीधे जड़ क्षेत्र में जल देकर 85–95% जल उपयोग दक्षता प्रदान करती है।"),
        ("Which oilseed crop is known as the 'Queen of Oilseeds' due to high oil stability?", "उच्च तेल स्थिरता के कारण किस तिलहनी फसल को 'तिलहनों की रानी' कहा जाता है?",
         ["Groundnut", "Sesame", "Mustard", "Sunflower"], ["मूँगफली", "तिल", "सरसों", "सूरजमुखी"], 1,
         "Sesame (Sesamum indicum) contains sesamol antioxidant giving exceptional shelf stability.",
         "तिल में सेसामॉल एंटीऑक्सीडेंट होता है जिससे इसके तेल की गुणवत्ता लंबे समय तक बनी रहती है।"),
        ("Retting is an essential microbial post-harvest process associated with:", "रेटिंग (सड़ाना) एक आवश्यक सूक्ष्मजीवी फसल-उपरांत प्रक्रिया है जो किससे संबंधित है?",
         ["Cotton", "Jute", "Sugarcane", "Tobacco"], ["कपास", "जूट", "गन्ना", "तंबाकू"], 1,
         "Retting uses anaerobic bacteria to separate bast fibre cleanly from jute woody stems.",
         "रेटिंग में सूक्ष्मजीवों द्वारा जूट के तने से रेशे को अलग किया जाता है।"),
        ("The optimum depth of sowing for dwarf Mexican wheat varieties is:", "बौनी मैक्सिकन गेहूँ किस्मों की बुवाई की उपयुक्त गहराई कितनी होती है?",
         ["2–3 cm", "4–5 cm", "8–10 cm", "12–15 cm"], ["2–3 सेमी", "4–5 सेमी", "8–10 सेमी", "12–15 सेमी"], 1,
         "Dwarf wheat has a short coleoptile (~5 cm), so sowing deeper than 5 cm reduces emergence.",
         "बौने गेहूँ का कोलियोप्टाइल छोटा होता है, अतः 4–5 सेमी गहराई पर बुवाई सर्वोत्तम है।"),
        ("Which crop requires 'Earthing Up' to prevent tuber greening (solanin formation)?", "कंदों को हरा होने (सोलेनिन बनने) से बचाने हेतु किस फसल में मिट्टी चढ़ाना आवश्यक है?",
         ["Onion", "Potato", "Carrot", "Radish"], ["प्याज", "आलू", "गाजर", "मूली"], 1,
         "Exposed potato tubers turn green due to toxic glycoalkaloid solanin; earthing up prevents it.",
         "धूप के संपर्क में आने से आलू में विषाक्त सोलेनिन बनता है जिसे मिट्टी चढ़ाकर रोका जाता है।"),
    ]
    for item in agronomy_qs:
        bank["agronomy"].append(q_obj("Part I · Agronomy", *item))

    # --- 3. SOIL SCIENCE ---
    soil_qs = [
        ("What is the nitrogen content (%) present in commercial granular Urea fertilizer?", "व्यावसायिक दानेदार यूरिया उर्वरक में नाइट्रोजन की मात्रा (%) कितनी होती है?",
         ["20.6%", "33.5%", "46.0%", "82.0%"], ["20.6%", "33.5%", "46.0%", "82.0%"], 2,
         "Urea [CO(NH2)2] contains 46% N in amide form and is the most widely used N fertilizer in India.",
         "यूरिया में एमाइड रूप में 46% नाइट्रोजन होता है।"),
        ("Which soil amendment is most commonly used to reclaim sodic (alkali) soils?", "क्षारीय (सोडिक) मृदा के सुधार हेतु सर्वाधिक प्रयुक्त मृदा सुधारक कौन सा है?",
         ["Agricultural lime", "Gypsum (CaSO4·2H2O)", "Rock phosphate", "Dolomite"],
         ["कृषि चूना", "जिप्सम (CaSO4·2H2O)", "रॉक फॉस्फेट", "डोलोमाइट"], 1,
         "Gypsum supplies soluble Ca2+ to replace excess exchangeable Na+ on soil clay colloids.",
         "जिप्सम घुलनशील कैल्शियम प्रदान कर मृदा से अतिरिक्त सोडियम को विस्थापित करता है।"),
        ("Khaira disease of rice is caused by the deficiency of which micronutrient?", "धान का खैरा रोग किस सूक्ष्म पोषक तत्व की कमी से होता है?",
         ["Iron (Fe)", "Zinc (Zn)", "Boron (B)", "Manganese (Mn)"],
         ["लौह (Fe)", "जस्ता (Zn)", "बोरॉन (B)", "मैंगनीज (Mn)"], 1,
         "Discovered by Y.L. Nene (1966) at Pantnagar; controlled by 0.5% ZnSO4 + 0.25% lime spray.",
         "वाई.एल. नेने (1966) द्वारा खोजा गया; 0.5% जिंक सल्फेट के छिड़काव से नियंत्रित होता है।"),
        ("Available soil water for plant uptake lies between which two moisture constants?", "पौधों के लिए उपलब्ध मृदा जल किन दो नमी स्थिरांकों के बीच स्थित होता है?",
         ["Saturation and Field Capacity", "Field Capacity and Permanent Wilting Point", "PWP and Hygroscopic Coefficient", "Oven dry and Saturation"],
         ["संतृप्ति और क्षेत्र क्षमता", "क्षेत्र क्षमता और स्थायी म्लानि बिंदु", "स्थायी म्लानि बिंदु और आर्द्रताग्राही गुणांक", "ओवन शुष्क और संतृप्ति"], 1,
         "Available water is held between Field Capacity (−0.33 bar) and PWP (−15 bar).",
         "उपलब्ध जल क्षेत्र क्षमता (−0.33 बार) और स्थायी म्लानि बिंदु (−15 बार) के बीच रहता है।"),
        ("What is the N and P2O5 percentage in Di-Ammonium Phosphate (DAP)?", "डाई-अमोनियम फॉस्फेट (DAP) में नाइट्रोजन और P2O5 की मात्रा कितनी होती है?",
         ["18% N and 46% P2O5", "20% N and 20% P2O5", "12% N and 32% P2O5", "46% N and 18% P2O5"],
         ["18% N और 46% P2O5", "20% N और 20% P2O5", "12% N और 32% P2O5", "46% N और 18% P2O5"], 0,
         "DAP contains 18% ammoniacal N and 46% P2O5 (total 64% plant nutrients).",
         "DAP में 18% नाइट्रोजन तथा 46% फॉस्फोरस (P2O5) होता है।"),
        ("Which biofertilizer is a free-living aerobic nitrogen fixer used in cereals and vegetables?", "अनाज व सब्जियों में प्रयुक्त मुक्त-जीवी वायवीय नाइट्रोजन स्थिरीकरण जैव-उर्वरक कौन सा है?",
         ["Rhizobium", "Azotobacter", "Frankia", "Azolla"], ["राइजोबियम", "एजोटोबैक्टर", "फ्रैंकिया", "अजोला"], 1,
         "Azotobacter fixes atmospheric N non-symbiotically in non-legume crops.",
         "एजोटोबैक्टर गैर-दलहनी फसलों में स्वतंत्र रूप से नाइट्रोजन स्थिरीकरण करता है।"),
        ("Black cotton soils (Vertisols) swell when wet and crack deeply when dry due to:", "काली कपास मिट्टी (वर्टिसोल) गीली होने पर फूलती है और सूखने पर दरारें पड़ती हैं, जिसका कारण है:",
         ["Kaolinite clay", "Montmorillonite clay", "Illite clay", "Chlorite clay"],
         ["काओलिनाइट क्ले", "मॉन्टमोरिलोनाइट क्ले", "इलाइट क्ले", "क्लोराइट क्ले"], 1,
         "2:1 expanding-type Montmorillonite clay gives Vertisols high CEC and self-mulching cracks.",
         "2:1 विस्तारशील मॉन्टमोरिलोनाइट क्ले के कारण काली मिट्टी में गहरी दरारें पड़ती हैं।"),
        ("Whiptail disorder in cauliflower is caused by the deficiency of:", "फूलगोभी में व्हिपटेल (Whiptail) विकार किस तत्व की कमी से होता है?",
         ["Boron", "Molybdenum", "Copper", "Sulphur"], ["बोरॉन", "मोलिब्डेनम", "ताँबा", "सल्फर"], 1,
         "Molybdenum deficiency (especially in acidic soils) causes narrow strap-like cauliflower leaves.",
         "अम्लीय मृदा में मोलिब्डेनम की कमी से फूलगोभी में व्हिपटेल विकार होता है।"),
        ("Which soil order covers the largest geographical area in India?", "भारत के सर्वाधिक भौगोलिक क्षेत्रफल पर कौन सा मृदा वर्ग (Soil Order) फैला है?",
         ["Vertisols", "Inceptisols", "Aridisols", "Oxisols"], ["वर्टिसोल्स", "इन्सेप्टिसोल्स", "एरिडिसोल्स", "ऑक्सिसोल्स"], 1,
         "Inceptisols (~39.7% of India's area) dominate the fertile Indo-Gangetic alluvial plains.",
         "इन्सेप्टिसोल्स (लगभग 39.7%) भारत के सर्वाधिक क्षेत्रफल पर विस्तृत हैं।"),
        ("The average particle density of normal mineral agricultural soil is:", "सामान्य खनिज कृषि मृदा का औसत कण घनत्व (Particle Density) कितना होता है?",
         ["1.33 g/cm³", "2.65 g/cm³", "3.45 g/cm³", "1.95 g/cm³"], ["1.33 g/cm³", "2.65 g/cm³", "3.45 g/cm³", "1.95 g/cm³"], 1,
         "Particle density averages 2.65 g/cm³ (quartz density), while bulk density averages 1.33 g/cm³.",
         "मृदा का औसत कण घनत्व 2.65 g/cm³ तथा स्थूल घनत्व 1.33 g/cm³ होता है।"),
        ("A saline soil is characterized by ECe > 4 dS/m, ESP < 15%, and pH:", "लवणीय मृदा की विशेषता ECe > 4 dS/m, ESP < 15% और pH कितना होता है?",
         ["Less than 8.5", "More than 8.5", "Exactly 10.0", "Below 4.5"],
         ["8.5 से कम", "8.5 से अधिक", "ठीक 10.0", "4.5 से कम"], 0,
         "Saline soils (White alkali) have ECe > 4 dS/m, ESP < 15%, and pH < 8.5.",
         "लवणीय मृदा में ECe > 4 dS/m, ESP < 15% तथा pH 8.5 से कम होता है।"),
        ("Which nutrient is the central metallic atom inside every chlorophyll molecule?", "प्रत्येक क्लोरोफिल अणु के केंद्र में कौन सा धात्विक पोषक तत्व स्थित होता है?",
         ["Iron (Fe)", "Magnesium (Mg)", "Manganese (Mn)", "Calcium (Ca)"],
         ["लौह (Fe)", "मैग्नीशियम (Mg)", "मैंगनीज (Mn)", "कैल्शियम (Ca)"], 1,
         "Magnesium occupies the center of the porphyrin ring in chlorophyll.",
         "मैग्नीशियम क्लोरोफिल के पॉर्फिरिन वलय का केंद्रीय परमाणु है।"),
    ]
    for item in soil_qs:
        bank["soil"].append(q_obj("Part I · Soil Science", *item))

    # --- 4. GPB (GENETICS & PLANT BREEDING) ---
    gpb_qs = [
        ("The phenomenon where an F1 hybrid outperforms both of its parents is termed:", "वह घटना जिसमें F1 संकर अपने दोनों जनकों से श्रेष्ठ प्रदर्शन करता है, कहलाती है:",
         ["Inbreeding depression", "Heterosis", "Epistasis", "Pleiotropy"],
         ["अंतःप्रजनन अवसाद", "संकर ओज (Heterosis)", "प्रबलता", "बहुप्रभाविता"], 1,
         "Coined by G.H. Shull (1914); superiority over better parent is heterobeltiosis.",
         "जी.एच. शल (1914) ने संकर ओज (Heterosis) शब्द दिया।"),
        ("In Cytoplasmic-Genetic Male Sterility (CGMS), which line maintains the male-sterile A-line?", "कोशिकाद्रव्यी-आनुवंशिक नर बंध्यता (CGMS) में नर बंध्य A-लाइन को कौन सी लाइन बनाए रखती है?",
         ["B-line (Maintainer)", "R-line (Restorer)", "C-line", "F2-line"],
         ["B-लाइन (अनुरक्षक)", "R-लाइन (पुनर्स्थापक)", "C-लाइन", "F2-लाइन"], 0,
         "B-line is isogenic to A-line with fertile cytoplasm; R-line restores fertility in F1 hybrid.",
         "B-लाइन A-लाइन के समजीनी होती है और नर बंध्यता बनाए रखती है।"),
        ("Pure-line selection is the standard breeding method primarily applied to:", "शुद्ध वंशक्रम चयन (Pure-line selection) मुख्यतः किन फसलों में प्रयुक्त होता है?",
         ["Self-pollinated crops", "Cross-pollinated crops", "Clonally propagated trees", "Apomictic grasses"],
         ["स्व-परागित फसलें", "पर-परागित फसलें", "वानस्पतिक प्रवर्धित वृक्ष", "असंगजनित घास"], 0,
         "Proposed by Johannsen (1903) in Princess bean; yields genetically uniform homozygous varieties.",
         "जोहान्सन (1903) द्वारा प्रतिपादित यह विधि स्व-परागित फसलों हेतु मानक है।"),
        ("Which chemical is widely used in plant breeding to induce artificial polyploidy (chromosome doubling)?", "पादप प्रजनन में कृत्रिम बहुगुणिता (गुणसूत्र द्विगुणन) प्रेरित करने हेतु कौन सा रसायन प्रयुक्त होता है?",
         ["EMS", "Colchicine", "Gibberellin", "Ethidium bromide"],
         ["EMS", "कोल्चिसिन", "जिबरेलिन", "एथीडियम ब्रोमाइड"], 1,
         "Colchicine (from Colchicum autumnale) inhibits spindle fiber formation during metaphase.",
         "कोल्चिसिन मेटाफेज में स्पिंडल फाइबर निर्माण रोककर गुणसूत्र संख्या दोगुनी करता है।"),
        ("The first man-made cereal crop developed by crossing Wheat and Rye is:", "गेहूँ और राई के संकरण से विकसित प्रथम मानव-निर्मित अनाज फसल कौन सी है?",
         ["Triticale", "Raphanobrassica", "Pomato", "Bollgard"],
         ["ट्रिटिकेल", "रैफेनोब्रेसिका", "पोमैटो", "बोलगार्ड"], 0,
         "Triticale (Triticum × Secale) was first synthesized by Rimpau (1890).",
         "ट्रिटिकेल (गेहूँ × राई) प्रथम मानव-निर्मित अनाज फसल है।"),
        ("What is the phenotypic F2 ratio for a classic Mendelian dihybrid cross?", "क्लासिक मेंडेलियन द्विसंकर क्रॉस का F2 दृश्यरूप (phenotypic) अनुपात क्या है?",
         ["3:1", "1:2:1", "9:3:3:1", "9:7"], ["3:1", "1:2:1", "9:3:3:1", "9:7"], 2,
         "Independent assortment of two traits yields 9:3:3:1 phenotypic ratio in F2.",
         "दो लक्षणों के स्वतंत्र अपव्यूहन से F2 में 9:3:3:1 अनुपात प्राप्त होता है।"),
        ("Single-cross hybrid maize production was revolutionized by the double-cross method proposed by:", "मक्का में द्विसंकरण (Double-cross) संकर बीज उत्पादन विधि किसने प्रतिपादित की?",
         ["D.F. Jones (1918)", "G.H. Shull (1908)", "R.A. Fisher (1925)", "H. Nilsson-Ehle"],
         ["डी.एफ. जोन्स (1918)", "जी.एच. शल (1908)", "आर.ए. फिशर (1925)", "एच. निल्सन-एहले"], 0,
         "D.F. Jones (1918) proposed double cross (A×B) × (C×D) to make hybrid maize seed economical.",
         "डी.एफ. जोन्स (1918) ने संकर मक्का बीज उत्पादन को किफायती बनाने हेतु डबल क्रॉस विधि दी।"),
        ("Backcross breeding is most effective for transferring which type of trait?", "बैकक्रॉस प्रजनन किस प्रकार के लक्षण के स्थानांतरण हेतु सर्वाधिक प्रभावी है?",
         ["Polygenic yield traits", "Oligogenic disease resistance", "Cytoplasmic drought tolerance", "Complex quality traits"],
         ["बहुजीनी उपज लक्षण", "एकल/अल्पजीनी रोग प्रतिरोधकता", "कोशिकाद्रव्यी सूखा सहनशीलता", "जटिल गुणवत्ता लक्षण"], 1,
         "Backcrossing cleanly transfers 1–2 major genes (like rust resistance) into an elite cultivar.",
         "बैकक्रॉसिंग से रोग प्रतिरोधकता जैसे एकल या अल्पजीनी लक्षण श्रेष्ठ किस्म में डाले जाते हैं।"),
        ("The Center of Origin of Cultivated Rice (Oryza sativa) is:", "कृषि योग्य धान (Oryza sativa) का उत्पत्ति केंद्र कौन सा क्षेत्र है?",
         ["South-East Asia (Indo-Burma)", "Central America", "Ethiopia", "Mediterranean"],
         ["दक्षिण-पूर्व एशिया (भारत-बर्मा)", "मध्य अमेरिका", "इथियोपिया", "भूमध्यसागरीय क्षेत्र"], 0,
         "Vavilov identified the Indo-Burma region of South-East Asia as the primary center of rice.",
         "वाविलोव के अनुसार धान का प्राथमिक उत्पत्ति केंद्र भारत-बर्मा (दक्षिण-पूर्व एशिया) है।"),
        ("H-4, the world's first commercial cotton hybrid, was developed in India by:", "विश्व की प्रथम व्यावसायिक संकर कपास किस्म H-4 भारत में किसके द्वारा विकसित की गई?",
         ["Dr. C.T. Patel", "Dr. M.S. Swaminathan", "Dr. B.P. Pal", "Dr. Pushkarnath"],
         ["डॉ. सी.टी. पटेल", "डॉ. एम.एस. स्वामीनाथन", "डॉ. बी.पी. पाल", "डॉ. पुष्करनाथ"], 0,
         "Dr. C.T. Patel developed Hybrid-4 (Gujarat-67 × American Nectariless) in 1970 at Surat.",
         "डॉ. सी.टी. पटेल ने 1970 में सूरत में विश्व की प्रथम संकर कपास H-4 विकसित की।"),
    ]
    for item in gpb_qs:
        bank["gpb"].append(q_obj("Part I · Genetics & Breeding", *item))

    # --- 5. PLANT PHYSIOLOGY ---
    physio_qs = [
        ("Which enzyme catalyzes the first step of glycolysis (glucose → glucose-6-phosphate) requiring Mg2+?", "ग्लाइकोलाइसिस के प्रथम चरण (ग्लूकोज → ग्लूकोज-6-फॉस्फेट) को Mg2+ की उपस्थिति में कौन सा एंजाइम उत्प्रेरित करता है?",
         ["Hexokinase", "RuBisCO", "PEP carboxylase", "Pyruvate kinase"],
         ["हेक्सोकाइनेज", "रुबिस्को", "PEP कार्बोक्सिलेज", "पाइरुवेट काइनेज"], 0,
         "Hexokinase phosphorylates glucose using ATP with Mg2+ as an essential cofactor.",
         "हेक्सोकाइनेज एंजाइम Mg2+ सह-कारक की उपस्थिति में ग्लूकोज का फॉस्फोरीलेशन करता है।"),
        ("Synthesis of glucose from non-carbohydrate precursors (fats/amino acids) is known as:", "गैर-कार्बोहाइड्रेट स्रोतों (वसा/अमीनो अम्ल) से ग्लूकोज के संश्लेषण को क्या कहते हैं?",
         ["Glycolysis", "Gluconeogenesis", "Photorespiration", "Fermentation"],
         ["ग्लाइकोलाइसिस", "ग्लूकोनियोजेनेसिस", "प्रकाश-श्वसन", "किण्वन"], 1,
         "Gluconeogenesis converts fatty acids (via glyoxylate cycle) into sucrose in germinating oilseeds.",
         "ग्लूकोनियोजेनेसिस अंकुरित तिलहनी बीजों में वसा को शर्करा में बदलता है।"),
        ("Which plant hormone is known as the 'Stress Hormone' because it triggers stomatal closure?", "रंध्र बंद करने के कारण किस पादप हार्मोन को 'तनाव हार्मोन' (Stress Hormone) कहा जाता है?",
         ["Auxin", "Gibberellin", "Abscisic Acid (ABA)", "Cytokinin"],
         ["ऑक्सिन", "जिबरेलिन", "एब्सिसिक अम्ल (ABA)", "साइटोकाइनिन"], 2,
         "ABA accumulates rapidly during drought to close stomata and induce seed dormancy.",
         "सूखे की स्थिति में ABA तेजी से संचित होकर रंध्र बंद करता है और जल हानि रोकता है।"),
        ("Kranz leaf anatomy and absence of photorespiration are hallmarks of:", "क्रांज (Kranz) पत्ती संरचना और प्रकाश-श्वसन का अभाव किसकी विशेषता है?",
         ["C3 plants (Wheat, Rice)", "C4 plants (Maize, Sugarcane)", "CAM plants (Pineapple)", "Bryophytes"],
         ["C3 पौधे (गेहूँ, धान)", "C4 पौधे (मक्का, गन्ना)", "CAM पौधे (अनानास)", "ब्रायोफाइट्स"], 1,
         "C4 crops (maize, sorghum, sugarcane, bajra) use PEP carboxylase and Kranz bundle-sheath cells.",
         "C4 फसलों (मक्का, ज्वार, गन्ना) में क्रांज संरचना के कारण प्रकाश-श्वसन नहीं होता।"),
        ("Which gaseous plant growth regulator promotes fruit ripening and femaleness in cucurbits?", "कौन सा गैसीय पादप वृद्धि नियामक फल पकाने और कद्दूवर्गीय फसलों में मादा पुष्प बढ़ाता है?",
         ["Ethylene", "Kinetin", "IBA", "Maleic hydrazide"],
         ["एथिलीन", "काइनेटिन", "IBA", "मेलिक हाइड्राजाइड"], 0,
         "Ethylene (commercial form: Ethephon/Ethrel) ripens climacteric fruits and breaks groundnut dormancy.",
         "एथिलीन (एथ्रेल) फलों को पकाने और मूँगफली की सुषुप्तावस्था तोड़ने में प्रयुक्त होता है।"),
        ("Which plant growth retardant is sprayed on onion before harvest to prevent sprouting in storage?", "भंडारण में प्याज के अंकुरण को रोकने हेतु कटाई से पूर्व किस वृद्धि अवरोधक का छिड़काव किया जाता है?",
         ["Maleic Hydrazide (MH)", "GA3", "NAA", "2,4-D"],
         ["मेलिक हाइड्राजाइड (MH)", "GA3", "NAA", "2,4-D"], 0,
         "Spraying Maleic Hydrazide (2000–2500 ppm) 15 days before harvest prevents onion sprouting.",
         "कटाई के 15 दिन पूर्व मेलिक हाइड्राजाइड का छिड़काव भंडारण में प्याज का अंकुरण रोकता है।"),
        ("The phenomenon of flowering induction by prolonged exposure to low temperature is:", "लंबे समय तक कम तापमान के प्रभाव से पुष्पन प्रेरित होने की प्रक्रिया क्या कहलाती है?",
         ["Photoperiodism", "Vernalization", "Etiolation", "Abscission"],
         ["दीप्तिकालिता", "वसंतीकरण (Vernalization)", "पांडुरता", "विलगन"], 1,
         "Vernalization (chilling treatment) accelerates flowering in winter wheat, cabbage, and beet.",
         "वसंतीकरण (शीत उपचार) शीतकालीन गेहूँ, पत्तागोभी आदि में पुष्पन को प्रेरित करता है।"),
        ("Which PGR is commercially used as a rooting hormone in hardwood stem cuttings?", "कठोर तना कलमों में जड़ें निकालने हेतु कौन सा PGR व्यावसायिक रूप से प्रयुक्त होता है?",
         ["IBA (Indole Butyric Acid)", "ABA", "Ethylene", "Cycocel"],
         ["IBA (इंडोल ब्यूटिरिक अम्ल)", "ABA", "एथिलीन", "साइकोसेल"], 0,
         "IBA is the most effective auxin for inducing adventitious roots in stem cuttings.",
         "IBA तना कलमों में अपस्थानिक जड़ें विकसित करने हेतु सर्वश्रेष्ठ ऑक्सिन है।"),
    ]
    for item in physio_qs:
        bank["physio"].append(q_obj("Part I · Plant Physiology", *item))

    # --- 6. PLANT PATHOLOGY ---
    patho_qs = [
        ("Black scurf disease of potato tubers is caused by which fungal pathogen?", "आलू कंदों का ब्लैक स्कर्फ (Black scurf) रोग किस कवक रोगजनक के कारण होता है?",
         ["Rhizoctonia solani", "Phytophthora infestans", "Alternaria solani", "Fusarium oxysporum"],
         ["राइजोक्टोनिया सोलेनाई", "फाइटोफ्थोरा इन्फेस्टैंस", "अल्टरनेरिया सोलेनाई", "फ्यूजेरियम ऑक्सीस्पोरम"], 0,
         "Rhizoctonia solani forms hard black sclerotia ('dirt that won't wash off') on potato skin.",
         "राइजोक्टोनिया सोलेनाई आलू की सतह पर काले स्क्लेरोशिया बनाता है।"),
        ("Charcoal rot of sorghum, maize, and soybean is caused by:", "ज्वार, मक्का और सोयाबीन का चारकोल रॉट (Charcoal rot) रोग किसके कारण होता है?",
         ["Macrophomina phaseolina", "Puccinia graminis", "Ustilago tritici", "Sclerospora graminicola"],
         ["मैक्रोफोमिना फेजियोलिना", "पक्सीनिया ग्रैमिनिस", "अस्टिलागो ट्रिटिसाई", "स्क्लेरोस्पोरा ग्रैमिनिकोला"], 0,
         "Macrophomina phaseolina thrives under hot, dry post-flowering stress causing stalk lodging.",
         "मैक्रोफोमिना फेजियोलिना गर्म व शुष्क तनाव में तने को सड़ाकर फसल गिरा देता है।"),
        ("Loose smut of wheat (Ustilago nuda tritici) is classified as:", "गेहूँ का अनावृत कंडुआ (Loose smut) रोग किस प्रकार का बीजजनित रोग है?",
         ["Externally seed-borne", "Internally seed-borne", "Strictly soil-borne", "Insect-transmitted viral"],
         ["बाह्य बीजजनित", "आंतरिक बीजजनित", "पूर्णतः मृदाजनित", "कीट-जनित विषाणु"], 1,
         "Dormant mycelium resides inside the wheat embryo; controlled by Carboxin (Vitavax) or solar heat.",
         "इसका कवकजाल बीज के भ्रूण के भीतर रहता है; कारबॉक्सिन (विटावैक्स) से नियंत्रित होता है।"),
        ("Karnal bunt of wheat, affecting export seed quality, is caused by:", "गेहूँ का करनाल बंट रोग (जो निर्यात बीज गुणवत्ता प्रभावित करता है) किसके कारण होता है?",
         ["Neovossia indica", "Puccinia striiformis", "Bipolaris sorokiniana", "Erysiphe graminis"],
         ["नियोवोसिया इंडिका", "पक्सीनिया स्ट्राइफॉर्मिस", "बाइपोलैरिस सोरोकिनियाना", "एरीसिफी ग्रैमिनिस"], 0,
         "Neovossia (Tilletia) indica gives a fishy trimethylamine odour to infected wheat grains.",
         "नियोवोसिया इंडिका संक्रमित दानों में मछली जैसी (ट्राइमेथिलएमीन) गंध पैदा करता है।"),
        ("The Great Bengal Famine of 1943 was triggered by which rice disease?", "1943 का भीषण बंगाल अकाल धान के किस रोग के कारण पड़ा था?",
         ["Brown spot (Helminthosporium oryzae)", "Rice blast", "Bacterial leaf blight", "Sheath blight"],
         ["भूरा धब्बा (हेल्मिंथोस्पोरियम ओराइजी)", "धान का झोंका", "जीवाणु पत्ती झुलसा", "शीथ ब्लाइट"], 0,
         "Brown spot caused by Bipolaris (Helminthosporium) oryzae devastated Bengal's 1942–43 rice crop.",
         "हेल्मिंथोस्पोरियम ओराइजी द्वारा उत्पन्न भूरा धब्बा रोग 1943 के बंगाल अकाल का कारण बना।"),
        ("Bordeaux mixture, the first commercial fungicide, was discovered by Millardet (1885) using:", "प्रथम व्यावसायिक कवकनाशी बोर्डो मिश्रण की खोज मिलार्डेट (1885) ने किनसे की थी?",
         ["Copper sulphate + Lime + Water", "Sulphur + Lime + Water", "Zinc sulphate + Urea", "Mercury + Talc"],
         ["कॉपर सल्फेट + चूना + पानी", "सल्फर + चूना + पानी", "जिंक सल्फेट + यूरिया", "पारा + टैल्क"], 0,
         "Bordeaux mixture (CuSO4 : CaO : Water) was discovered against downy mildew of grape.",
         "बोर्डो मिश्रण (नीला थोथा + चूना + पानी) अंगूर के मृदुरोमिल आसिता रोग हेतु खोजा गया।"),
        ("Late blight of potato (Irish Famine 1845) is caused by:", "आलू का पछेती झुलसा (आयरिश अकाल 1845) किस रोगजनक के कारण होता है?",
         ["Phytophthora infestans", "Alternaria solani", "Synchytrium endobioticum", "Ralstonia solanacearum"],
         ["फाइटोफ्थोरा इन्फेस्टैंस", "अल्टरनेरिया सोलेनाई", "सिनकाइट्रियम एंडोबायोटिकम", "रैल्स्टोनिया सोलेनेसियरम"], 0,
         "Phytophthora infestans (an oomycete) caused the historic 1845 Irish potato famine.",
         "फाइटोफ्थोरा इन्फेस्टैंस ने 1845 का ऐतिहासिक आयरिश आलू अकाल उत्पन्न किया।"),
        ("Bacterial Leaf Blight (BLB) of rice showing 'kresek' symptom is caused by:", "धान का जीवाणु पत्ती झुलसा (BLB) जिसमें 'क्रेसेक' लक्षण दिखता है, किसके कारण होता है?",
         ["Xanthomonas oryzae pv. oryzae", "Magnaporthe oryzae", "Pseudomonas syringae", "Erwinia carotovora"],
         ["जैंथोमोनास ओराइजी", "मैग्नापोर्थे ओराइजी", "स्यूडोमोनास सिरिंजी", "इरविनिया कैरोटोवोरा"], 0,
         "Xanthomonas oryzae pv. oryzae causes bacterial ooze and seedling wilting (kresek).",
         "जैंथोमोनास ओराइजी जीवाणु धान में क्रेसेक और पत्ती झुलसा लक्षण पैदा करता है।"),
    ]
    for item in patho_qs:
        bank["patho"].append(q_obj("Part I · Plant Pathology", *item))

    # --- 7. ENTOMOLOGY ---
    ento_qs = [
        ("Which stored-grain pest is an internal feeder of whole wheat and rice grains with a prominent snout?", "कौन सा भंडारण कीट लंबी सूंड के साथ साबुत गेहूँ व चावल के दानों के भीतर भोजन करता है?",
         ["Sitophilus oryzae (Rice weevil)", "Tribolium castaneum", "Oryzaephilus surinamensis", "Corcyra cephalonica"],
         ["सिटोफिलस ओराइजी (चावल घुन)", "ट्राइबोलियम कैस्टेनियम", "ओराइजेफिलस सुरिनामेंसिस", "कोरसायरा सिफैलोनिका"], 0,
         "Rice weevil (Sitophilus oryzae) is a primary internal feeder; Tribolium is a secondary feeder.",
         "चावल घुन (सिटोफिलस ओराइजी) प्रमुख आंतरिक भंडारण कीट है।"),
        ("Pulse beetle (Callosobruchus chinensis) is the most destructive storage pest of:", "पल्स बीटल (Callosobruchus chinensis) किसका सर्वाधिक विनाशकारी भंडारण कीट है?",
         ["Stored pulses (gram, mung, arhar)", "Stored wheat flour", "Stored potato tubers", "Cotton lint"],
         ["भंडारित दलहन (चना, मूँग, अरहर)", "भंडारित गेहूँ का आटा", "भंडारित आलू कंद", "कपास रेशा"], 0,
         "Bruchids lay white eggs glued to pulse seed coats and larvae bore inside cotyledons.",
         "पल्स बीटल दलहनी बीजों की सतह पर सफेद अंडे देता है और लार्वा दाने को खोखला कर देता है।"),
        ("Which fumigant tablet (releasing phosphine gas) is standard for commercial seed godown fumigation?", "व्यावसायिक बीज गोदामों में धूम्रीकरण हेतु फॉस्फीन गैस छोड़ने वाली कौन सी गोली प्रयुक्त होती है?",
         ["Aluminium phosphide", "Malathion dust", "Chlorpyrifos", "Imidacloprid"],
         ["एल्युमिनियम फॉस्फाइड", "मैलाथियान चूर्ण", "क्लोरपायरीफॉस", "इमिडाक्लोप्रिड"], 0,
         "Aluminium phosphide (3 g tablet per tonne) releases PH3 gas without impairing seed germination.",
         "एल्युमिनियम फॉस्फाइड (3 ग्राम/टन) अंकुरण को नुकसान पहुँचाए बिना भंडारण कीट नष्ट करता है।"),
        ("Khapra beetle (Trogoderma granarium) damages stored grains strictly in which life stage?", "खपरा बीटल (Trogoderma granarium) अपने किस जीवन चरण में भंडारित अनाज को नुकसान पहुँचाता है?",
         ["Grub (Larval) stage only", "Adult beetle only", "Pupal stage", "Egg stage"],
         ["केवल लार्वा (ग्रब) अवस्था", "केवल वयस्क भृंग", "प्यूपा अवस्था", "अंडा अवस्था"], 0,
         "Only the hairy grubs of Trogoderma granarium feed on grain embryos; adults do not feed.",
         "खपरा बीटल के केवल रोयेदार लार्वा ही अनाज के भ्रूण को खाते हैं, वयस्क नहीं खाते।"),
        ("Trichogramma chilonis is a widely used biological egg parasitoid against:", "ट्राइकोग्रामा काइलोनिस किस कीट के विरुद्ध सर्वाधिक प्रयुक्त जैविक अंडा परजीवी है?",
         ["Lepidopteran borers & bollworms", "Sucking aphids & whiteflies", "Termites & white grubs", "Storage weevils"],
         ["लेपिडोप्टेरा छेदक व बॉलवर्म", "रस चूसने वाले माहू व सफेद मक्खी", "दीमक व सफेद गिडार", "भंडारण घुन"], 0,
         "Trichogramma parasitizes eggs of sugarcane borers, cotton bollworms, and rice leaf folder.",
         "ट्राइकोग्रामा गन्ना छेदक व कपास बॉलवर्म के अंडों को नष्ट करने वाला जैविक मित्र कीट है।"),
        ("Which insect order includes the largest number of agricultural crop pests (beetles & weevils)?", "किस कीट गण (Order) में सर्वाधिक संख्या में कृषि कीट (भृंग व घुन) शामिल हैं?",
         ["Coleoptera", "Hemiptera", "Diptera", "Orthoptera"],
         ["कोलियोप्टेरा", "हेमिप्टेरा", "डिप्टेरा", "ऑर्थोप्टेरा"], 0,
         "Coleoptera is the largest insect order (~40% of all insects), characterized by hard elytra.",
         "कोलियोप्टेरा सबसे बड़ा कीट गण है जिसमें कठोर अग्रपंख (एलाइट्रा) होते हैं।"),
        ("Economic Threshold Level (ETL) in Integrated Pest Management (IPM) is defined as:", "एकीकृत कीट प्रबंधन (IPM) में आर्थिक दहलीज स्तर (ETL) किसे कहते हैं?",
         ["Pest density where control measures must start", "Pest density causing zero yield loss", "Total eradication of all insects", "Post-harvest damage threshold"],
         ["वह कीट घनत्व जहाँ नियंत्रण उपाय शुरू करने चाहिए", "शून्य उपज हानि वाला स्तर", "सभी कीटों का पूर्ण उन्मूलन", "कटाई-उपरांत क्षति स्तर"], 0,
         "Control action is triggered at ETL to prevent pest population from reaching Economic Injury Level (EIL).",
         "कीट संख्या को आर्थिक क्षति स्तर (EIL) तक पहुँचने से रोकने हेतु ETL पर नियंत्रण किया जाता है।"),
        ("Dead heart in young rice plants and white ear at heading are caused by:", "धान के पौधों में 'डेड हार्ट' और बाली अवस्था में 'सफेद बाली' किस कीट के कारण होती है?",
         ["Yellow stem borer (Scirpophaga incertulas)", "Brown plant hopper", "Rice gundhi bug", "Gall midge"],
         ["पीला तना छेदक", "भूरा फुदका (BPH)", "धान का गंधी कीट", "गॉल मिज"], 0,
         "Yellow stem borer larvae bore into stems, killing central shoots (dead heart) or panicles (white ear).",
         "पीला तना छेदक तने को काटकर डेड हार्ट और सफेद बाली उत्पन्न करता है।"),
    ]
    for item in ento_qs:
        bank["ento"].append(q_obj("Part I · Entomology", *item))

    # --- 8. HORTICULTURE ---
    hort_qs = [
        ("What is the edible botanical part of Litchi (Litchi chinensis)?", "लीची (Litchi chinensis) का खाने योग्य वानस्पतिक भाग कौन सा है?",
         ["Fleshy aril", "Mesocarp", "Thalamus", "Endosperm"],
         ["मांसल एरिल (Fleshy aril)", "मध्यफलभित्ति", "पुष्पासन", "भ्रूणपोष"], 0,
         "The juicy translucent edible portion of litchi is the fleshy aril (third integument).",
         "लीची का रसीला खाने योग्य भाग मांसल एरिल होता है।"),
        ("Which fruit is the richest natural source of Vitamin C (ascorbic acid) after Barbados cherry?", "बारबाडोस चेरी के बाद कौन सा फल विटामिन C का सर्वाधिक समृद्ध प्राकृतिक स्रोत है?",
         ["Aonla (Indian gooseberry)", "Mango", "Banana", "Papaya"],
         ["आँवला", "आम", "केला", "पपीता"], 0,
         "Aonla contains ~600 mg Vitamin C per 100 g edible pulp.",
         "आँवले के 100 ग्राम गूदे में लगभग 600 मिग्रा विटामिन C पाया जाता है।"),
        ("Veneer grafting is the commercial propagation method widely used in:", "वीनियर ग्राफ्टिंग किस फल वृक्ष के व्यावसायिक प्रवर्धन की प्रमुख विधि है?",
         ["Mango", "Banana", "Pineapple", "Strawberry"], ["आम", "केला", "अनानास", "स्ट्रॉबेरी"], 0,
         "Veneer and softwood grafting are standard commercial propagation methods in mango.",
         "आम के व्यावसायिक प्रवर्धन हेतु वीनियर व सॉफ्टवुड ग्राफ्टिंग प्रमुख विधियाँ हैं।"),
        ("Blossom-end rot (BER) of tomato is a physiological disorder caused by deficiency of:", "टमाटर का ब्लॉसम-एंड रॉट (BER) किस पोषक तत्व की कमी से होने वाला कायिक विकार है?",
         ["Calcium (Ca)", "Boron (B)", "Potassium (K)", "Zinc (Zn)"],
         ["कैल्शियम (Ca)", "बोरॉन (B)", "पोटेशियम (K)", "जस्ता (Zn)"], 0,
         "Irregular moisture and localized Ca deficiency cause dark sunken lesions at tomato blossom end.",
         "कैल्शियम की कमी और अनियमित सिंचाई से टमाटर में ब्लॉसम-एंड रॉट होता है।"),
        ("Pungency in onion bulbs is due to the presence of which sulphur compound?", "प्याज के कंदों में तीखापन किस गंधक यौगिक की उपस्थिति के कारण होता है?",
         ["Allyl propyl disulphide", "Capsaicin", "Lycopene", "Solanin"],
         ["एलिल प्रोपाइल डाईसल्फाइड", "कैप्सैसिन", "लाइकोपीन", "सोलेनिन"], 0,
         "Allyl propyl disulphide causes pungency in onion; diallyl disulphide in garlic.",
         "प्याज में तीखापन एलिल प्रोपाइल डाईसल्फाइड के कारण होता है।"),
        ("True Potato Seed (TPS) technology in India was pioneered by:", "भारत में ट्रू पोटैटो सीड (TPS) तकनीक के जनक कौन माने जाते हैं?",
         ["Dr. S. Ramanujan", "Dr. M.S. Swaminathan", "Dr. K.L. Chadha", "Dr. G.S. Khush"],
         ["डॉ. एस. रामानुजन", "डॉ. एम.एस. स्वामीनाथन", "डॉ. के.एल. चड्ढा", "डॉ. जी.एस. खुश"], 0,
         "Dr. S. Ramanujan (first CPRI Director) pioneered TPS; 100–150 g TPS replaces 2.5 t tubers/ha.",
         "डॉ. एस. रामानुजन ने TPS तकनीक विकसित की; 100–150 ग्राम TPS एक हेक्टेयर के लिए पर्याप्त है।"),
        ("Red colour in ripe tomato fruit is attributed to which carotenoid pigment?", "पके टमाटर के लाल रंग के लिए कौन सा कैरोटीनॉयड वर्णक उत्तरदायी है?",
         ["Lycopene", "Anthocyanin", "Beta-carotene", "Xanthophyll"],
         ["लाइकोपीन", "एंथोसाइनिन", "बीटा-कैरोटीन", "जैंथोफिल"], 0,
         "Lycopene synthesis peaks at 21–24°C and stops above 30°C.",
         "टमाटर का लाल रंग लाइकोपीन वर्णक के कारण होता है जो 21–24°C पर सर्वाधिक बनता है।"),
        ("Which fruit crop is classified as a non-climacteric fruit?", "निम्न में से कौन सा फल नॉन-क्लाइमेक्टेरिक (Non-climacteric) श्रेणी में आता है?",
         ["Grape", "Mango", "Banana", "Papaya"], ["अंगूर", "आम", "केला", "पपीता"], 0,
         "Grape, citrus, pomegranate, and litchi are non-climacteric and do not ripen after harvest.",
         "अंगूर, नींबूवर्गीय और अनार नॉन-क्लाइमेक्टेरिक फल हैं जो टूटने के बाद नहीं पकते।"),
    ]
    for item in hort_qs:
        bank["hort"].append(q_obj("Part I · Horticulture", *item))

    # --- 9. AGRI ECONOMICS, EXTENSION & ENGINEERING ---
    eee_qs = [
        ("Minimum Support Price (MSP) for major crops in India is recommended by:", "भारत में प्रमुख फसलों के लिए न्यूनतम समर्थन मूल्य (MSP) की सिफारिश कौन करता है?",
         ["CACP", "NABARD", "FCI", "NITI Aayog"], ["CACP", "नाबार्ड", "FCI", "नीति आयोग"], 0,
         "Commission for Agricultural Costs and Prices (CACP) recommends MSP; CCEA approves it.",
         "कृषि लागत एवं मूल्य आयोग (CACP) MSP की सिफारिश करता है।"),
        ("NABARD (National Bank for Agriculture and Rural Development) was established on:", "नाबार्ड (NABARD) की स्थापना किस तिथि को हुई थी?",
         ["12 July 1982", "1 April 1975", "2 October 1975", "15 August 1980"],
         ["12 जुलाई 1982", "1 अप्रैल 1975", "2 अक्टूबर 1975", "15 अगस्त 1980"], 0,
         "NABARD was established on 12 July 1982 on the recommendation of the B. Sivaraman Committee.",
         "बी. शिवरामन समिति की सिफारिश पर 12 जुलाई 1982 को नाबार्ड की स्थापना हुई।"),
        ("The Law of Diminishing Marginal Returns operates primarily in which zone of production function?", "ह्रासमान सीमांत प्रतिफल का नियम उत्पादन फलन के किस क्षेत्र (Zone) में कार्य करता है?",
         ["Zone II (Rational Zone)", "Zone I only", "Zone III only", "Outside production curve"],
         ["क्षेत्र II (तर्कसंगत क्षेत्र)", "केवल क्षेत्र I", "केवल क्षेत्र III", "उत्पादन वक्र के बाहर"], 0,
         "Zone II (where MPP > 0 and MPP < APP) is the rational economic decision zone for farmers.",
         "क्षेत्र II किसानों के लिए सर्वाधिक लाभकारी और तर्कसंगत उत्पादन क्षेत्र है।"),
        ("The Training and Visit (T&V) agricultural extension system was introduced in India by:", "भारत में प्रशिक्षण एवं भ्रमण (T&V) कृषि प्रसार प्रणाली किसके द्वारा शुरू की गई?",
         ["Daniel Benor (1974)", "Albert Mayer (1948)", "S.K. Dey (1952)", "F.L. Brayne (1920)"],
         ["डेनियल बेनोर (1974)", "अल्बर्ट मेयर (1948)", "एस.के. डे (1952)", "एफ.एल. ब्रेन (1920)"], 0,
         "Daniel Benor introduced the World Bank-assisted T&V system in Rajasthan & MP in 1974.",
         "डेनियल बेनोर ने 1974 में विश्व बैंक की सहायता से T&V प्रसार प्रणाली शुरू की।"),
        ("Krishi Vigyan Kendra (KVK) — the first one in India — was established in 1974 at:", "भारत का प्रथम कृषि विज्ञान केंद्र (KVK) वर्ष 1974 में कहाँ स्थापित किया गया था?",
         ["Puducherry", "Pantnagar", "Ludhiana", "Karnal"], ["पुडुचेरी", "पंतनगर", "लुधियाना", "करनाल"], 0,
         "First KVK was set up in 1974 at Puducherry under TNAU based on Mohan Singh Mehta Committee.",
         "मोहन सिंह मेहता समिति की सिफारिश पर प्रथम KVK 1974 में पुडुचेरी में स्थापित हुआ।"),
        ("The standard Power Take-Off (PTO) shaft speed of an agricultural tractor is:", "कृषि ट्रैक्टर के मानक पावर टेक-ऑफ (PTO) शाफ्ट की गति कितनी होती है?",
         ["540 rpm", "1200 rpm", "2400 rpm", "180 rpm"], ["540 rpm", "1200 rpm", "2400 rpm", "180 rpm"], 0,
         "Standard agricultural tractor PTO operates at 540 rpm (or 1000 rpm on heavy tractors).",
         "मानक कृषि ट्रैक्टर PTO 540 rpm पर संचालित होता है।"),
        ("Which primary tillage implement cuts, lifts, and completely inverts the furrow slice?", "कौन सा प्राथमिक जुताई यंत्र मिट्टी को काटकर, उठाकर पूरी तरह पलट देता है?",
         ["Mould board plough", "Cultivator", "Disc harrow", "Seed drill"],
         ["मोल्ड बोर्ड हल", "कल्टीवेटर", "डिस्क हैरो", "सीड ड्रिल"], 0,
         "Mould board plough achieves complete soil inversion and residue burial.",
         "मोल्ड बोर्ड हल मिट्टी की परत को काटकर पूरी तरह पलट देता है।"),
        ("Which instrument is used to measure the draft (pulling force) of tillage implements?", "जुताई यंत्रों का खिंचाव बल (Draft) मापने के लिए किस उपकरण का उपयोग होता है?",
         ["Dynamometer", "Tensiometer", "Anemometer", "Hygrometer"],
         ["डायनेमोमीटर", "टेंसियोमीटर", "एनीमोमीटर", "हाइग्रोमीटर"], 0,
         "Hydraulic or spring dynamometer measures horizontal draft force of farm implements.",
         "डायनेमोमीटर कृषि यंत्रों के खिंचाव बल (Draft) को मापता है।"),
    ]
    for item in eee_qs:
        bank["econ_ext_eng"].append(q_obj("Part I · Agri Econ / Ext / Engg", *item))

    return bank


def build_part2_bank() -> Dict[str, List[Dict]]:
    """Curated + parametric NSC Part II (30Q Aptitude: 6 official sections) bilingual question bank."""
    bank: Dict[str, List[Dict]] = {k: [] for k in [
        "reasoning", "quant", "msoffice", "english", "gk", "ca"
    ]}

    # 1. Reasoning (parametric + classic series/analogy/coding/blood/direction)
    for i in range(1, 21):
        a = i + 2
        seq = [a * k + (k * (k - 1)) // 2 for k in range(1, 6)]
        ans = a * 6 + 15
        opts = [str(ans), str(ans + 2), str(ans - 3), str(ans + 5)]
        pos = i % 4
        opts[0], opts[pos] = opts[pos], opts[0]
        bank["reasoning"].append(q_obj(
            "Part II · Reasoning",
            f"Find the next term in the number series: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, {seq[4]}, ?",
            f"संख्या श्रृंखला में अगला पद ज्ञात कीजिए: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, {seq[4]}, ?",
            opts, opts, pos,
            f"Consecutive differences increase by +1 each step; adding {ans - seq[4]} gives {ans}.",
            f"क्रमिक अंतर प्रत्येक पद में +1 बढ़ता है; {seq[4]} + {ans - seq[4]} = {ans}।"
        ))
    classic_reason = [
        ("Seed : Germination :: Bud : ?", "बीज : अंकुरण :: कली : ?",
         ["Flower", "Root", "Soil", "Water"], ["फूल", "जड़", "मिट्टी", "पानी"], 0,
         "A seed develops by germination; a bud develops into a flower.", "बीज से अंकुरण होता है और कली से फूल बनता है।"),
        ("Pointing to a man, Riya said, 'He is the only son of my grandfather's only son.' How is he related to Riya?",
         "एक पुरुष की ओर इशारा करते हुए रिया ने कहा, 'वह मेरे दादा के इकलौते पुत्र का इकलौता पुत्र है।' वह रिया का क्या है?",
         ["Brother", "Uncle", "Father", "Cousin"], ["भाई", "चाचा", "पिता", "चचेरा भाई"], 0,
         "Grandfather's only son is Riya's father; father's only son is Riya's brother.",
         "दादा का इकलौता पुत्र रिया का पिता है, और पिता का इकलौता पुत्र रिया का भाई है।"),
        ("If SEED is coded as TFFE, how is CROP coded?", "यदि SEED को TFFE लिखा जाए, तो CROP को कैसे लिखा जाएगा?",
         ["DSPQ", "DSQP", "CSPQ", "DRPQ"], ["DSPQ", "DSQP", "CSPQ", "DRPQ"], 0,
         "Each letter shifts +1 forward: C→D, R→S, O→P, P→Q (DSPQ).", "प्रत्येक अक्षर +1 आगे बढ़ता है: CROP → DSPQ।"),
        ("A farmer walks 4 km North, then turns right and walks 3 km East. How far is he from the starting point?",
         "एक किसान 4 किमी उत्तर चलता है, फिर दाएँ मुड़कर 3 किमी पूर्व चलता है। वह प्रारंभिक बिंदु से कितनी दूर है?",
         ["5 km", "7 km", "6 km", "4.5 km"], ["5 किमी", "7 किमी", "6 किमी", "4.5 किमी"], 0,
         "By Pythagoras theorem: sqrt(4² + 3²) = sqrt(25) = 5 km.", "पाइथागोरस प्रमेय से √(4² + 3²) = 5 किमी।"),
        ("Find the odd one out: Wheat, Rice, Maize, Mustard.", "विषम चुनिए: गेहूँ, धान, मक्का, सरसों।",
         ["Wheat", "Rice", "Maize", "Mustard"], ["गेहूँ", "धान", "मक्का", "सरसों"], 3,
         "Mustard is an oilseed crop while Wheat, Rice, and Maize are cereal crops.",
         "सरसों तिलहनी फसल है जबकि गेहूँ, धान और मक्का अनाज फसलें हैं।"),
    ]
    for item in classic_reason:
        bank["reasoning"].append(q_obj("Part II · Reasoning", *item))

    # 2. Quantitative Aptitude (parametric percentage/ratio/work/average/profit)
    for i in range(1, 21):
        base = 200 + i * 50
        pct = 10 + (i % 5) * 5
        val = (base * pct) // 100
        opts = [str(val), str(val + 15), str(val - 10), str(val + 25)]
        pos = (i + 1) % 4
        opts[0], opts[pos] = opts[pos], opts[0]
        bank["quant"].append(q_obj(
            "Part II · Quantitative Aptitude",
            f"What is {pct}% of {base} kg of certified seed?",
            f"{base} किग्रा प्रमाणित बीज का {pct}% कितना होगा?",
            [f"{o} kg" for o in opts], [f"{o} किग्रा" for o in opts], pos,
            f"({pct}/100) × {base} = {val} kg.", f"({pct}/100) × {base} = {val} किग्रा।"
        ))
    classic_quant = [
        ("A seed bag bought for ₹800 is sold for ₹960. What is the profit percentage?",
         "₹800 में खरीदा गया बीज का बैग ₹960 में बेचा गया। लाभ प्रतिशत क्या है?",
         ["15%", "20%", "25%", "18%"], ["15%", "20%", "25%", "18%"], 1,
         "Profit = 160; Profit % = (160 / 800) × 100 = 20%.", "लाभ = 160; लाभ % = (160/800)×100 = 20%।"),
        ("A can harvest a plot in 12 days and B in 6 days. Together they will finish it in:",
         "A एक खेत की कटाई 12 दिन में और B 6 दिन में करता है। दोनों मिलकर इसे कितने दिन में पूरा करेंगे?",
         ["4 days", "5 days", "3 days", "6 days"], ["4 दिन", "5 दिन", "3 दिन", "6 दिन"], 0,
         "Combined rate = 1/12 + 1/6 = 3/12 = 1/4 per day → 4 days.", "संयुक्त कार्य = 1/12 + 1/6 = 1/4 → 4 दिन।"),
        ("The average yield of 5 plots is 40 quintals. If one plot yielding 48 q is replaced by 38 q, the new average is:",
         "5 खेतों की औसत उपज 40 क्विंटल है। यदि 48 क्विंटल वाले खेत की जगह 38 क्विंटल हो, तो नया औसत होगा:",
         ["38 q", "39 q", "41 q", "37 q"], ["38 क्विंटल", "39 क्विंटल", "41 क्विंटल", "37 क्विंटल"], 0,
         "Total drops by 10 q across 5 plots → average drops by 2 q to 38 q.", "कुल योग 10 कम हुआ, अतः औसत 2 कम होकर 38 क्विंटल।"),
        ("If the ratio of N:P:K is 4:2:1 in 140 kg fertilizer mix, how much P is present?",
         "यदि 140 किग्रा उर्वरक मिश्रण में N:P:K का अनुपात 4:2:1 है, तो P की मात्रा कितनी है?",
         ["20 kg", "40 kg", "60 kg", "80 kg"], ["20 किग्रा", "40 किग्रा", "60 किग्रा", "80 किग्रा"], 1,
         "Sum of parts = 7; P = (2/7) × 140 = 40 kg.", "कुल भाग = 7; P = (2/7) × 140 = 40 किग्रा।"),
        ("Simple interest on ₹5,000 at 8% per annum for 3 years is:",
         "₹5,000 पर 8% वार्षिक दर से 3 वर्षों का साधारण ब्याज कितना होगा?",
         ["₹1,000", "₹1,200", "₹1,400", "₹1,500"], ["₹1,000", "₹1,200", "₹1,400", "₹1,500"], 1,
         "SI = (5000 × 8 × 3) / 100 = ₹1,200.", "साधारण ब्याज = (5000 × 8 × 3) / 100 = ₹1,200।"),
    ]
    for item in classic_quant:
        bank["quant"].append(q_obj("Part II · Quantitative Aptitude", *item))

    # 3. MS Office & Computer Basics
    ms_qs = [
        ("In MS Excel, every formula must begin with which symbol?", "MS Excel में प्रत्येक फॉर्मूला किस चिह्न से शुरू होना चाहिए?",
         ["=", "#", "@", "$"], ["=", "#", "@", "$"], 0, "All Excel formulas start with the equals sign (=).", "Excel में सभी फॉर्मूले (=) चिह्न से शुरू होते हैं।"),
        ("Which shortcut key is used to save a document in MS Word?", "MS Word में दस्तावेज़ सेव करने की शॉर्टकट कुंजी क्या है?",
         ["Ctrl + S", "Ctrl + P", "Ctrl + V", "Ctrl + Z"], ["Ctrl + S", "Ctrl + P", "Ctrl + V", "Ctrl + Z"], 0,
         "Ctrl + S saves the active file; Ctrl + P prints; Ctrl + Z undoes.", "Ctrl + S से फाइल सेव होती है।"),
        ("Which function key starts a Slide Show from the beginning in MS PowerPoint?", "MS PowerPoint में शुरुआत से स्लाइड शो चलाने हेतु कौन सी फंक्शन कुंजी है?",
         ["F2", "F5", "F7", "F12"], ["F2", "F5", "F7", "F12"], 1, "F5 starts from slide 1; Shift+F5 starts from current slide.", "F5 से पहली स्लाइड से स्लाइड शो शुरू होता है।"),
        ("Which shortcut checks spelling and grammar in MS Word?", "MS Word में स्पेलिंग और ग्रामर जाँचने की शॉर्टकट कुंजी कौन सी है?",
         ["F5", "F7", "F9", "F11"], ["F5", "F7", "F9", "F11"], 1, "F7 launches the Spelling & Grammar check tool.", "F7 स्पेलिंग और ग्रामर चेक खोलती है।"),
        ("In MS Excel, which function calculates the arithmetic mean of a cell range?", "MS Excel में सेल रेंज का अंकगणितीय औसत निकालने वाला फंक्शन कौन सा है?",
         ["=SUM()", "=AVERAGE()", "=COUNT()", "=MAX()"], ["=SUM()", "=AVERAGE()", "=COUNT()", "=MAX()"], 1,
         "=AVERAGE(A1:A10) computes the arithmetic mean.", "=AVERAGE() चयनित सेल का औसत निकालता है।"),
        ("What is the default file extension of modern MS Word documents?", "आधुनिक MS Word दस्तावेज़ों का डिफ़ॉल्ट फाइल एक्सटेंशन क्या है?",
         [".docx", ".xlsx", ".pptx", ".pdf"], [".docx", ".xlsx", ".pptx", ".pdf"], 0,
         ".docx is Word, .xlsx is Excel, and .pptx is PowerPoint.", "MS Word का डिफ़ॉल्ट एक्सटेंशन .docx है।"),
        ("Which keyboard shortcut is used to 'Undo' the last action in MS Office?", "MS Office में अंतिम कार्य को 'Undo' करने की शॉर्टकट कुंजी क्या है?",
         ["Ctrl + Z", "Ctrl + Y", "Ctrl + X", "Ctrl + C"], ["Ctrl + Z", "Ctrl + Y", "Ctrl + X", "Ctrl + C"], 0,
         "Ctrl + Z undoes the last action; Ctrl + Y redoes it.", "Ctrl + Z से Undo तथा Ctrl + Y से Redo होता है।"),
        ("In MS Excel, the intersection of a row and a column is called a:", "MS Excel में एक पंक्ति (row) और एक स्तंभ (column) के प्रतिच्छेदन को क्या कहते हैं?",
         ["Cell", "Sheet", "Formula", "Ribbon"], ["सेल (Cell)", "शीट", "फॉर्मूला", "रिबन"], 0,
         "Each cell has a unique address like A1 or C5.", "पंक्ति और स्तंभ का मिलन बिंदु सेल (Cell) कहलाता है।"),
        ("What does HTTP stand for in web browsing?", "वेब ब्राउज़िंग में HTTP का पूर्ण रूप क्या है?",
         ["HyperText Transfer Protocol", "High Tech Text Process", "Hyper Transfer Text Path", "Host Terminal Transfer Port"],
         ["हाइपरटेक्स्ट ट्रांसफर प्रोटोकॉल", "हाई टेक टेक्स्ट प्रोसेस", "हाइपर ट्रांसफर टेक्स्ट पाथ", "होस्ट टर्मिनल पोर्ट"], 0,
         "HTTP is the foundational protocol for transferring web pages.", "HTTP का पूर्ण रूप हाइपरटेक्स्ट ट्रांसफर प्रोटोकॉल है।"),
        ("Which shortcut aligns selected text to 'Justify' in MS Word?", "MS Word में चयनित टेक्स्ट को 'Justify' करने की शॉर्टकट कुंजी क्या है?",
         ["Ctrl + J", "Ctrl + E", "Ctrl + L", "Ctrl + R"], ["Ctrl + J", "Ctrl + E", "Ctrl + L", "Ctrl + R"], 0,
         "Ctrl+J Justify, Ctrl+E Center, Ctrl+L Left, Ctrl+R Right.", "Ctrl + J से टेक्स्ट दोनों किनारों पर बराबर (Justify) होता है।"),
    ]
    for item in ms_qs:
        bank["msoffice"].append(q_obj("Part II · MS Office & Computer", *item))

    # 4. English Grammar & Vocabulary
    eng_qs = [
        ("Choose the correctly spelled word:", "सही वर्तनी वाला शब्द चुनें:",
         ["Germination", "Germinetion", "Jermination", "Germinasion"],
         ["Germination", "Germinetion", "Jermination", "Germinasion"], 0,
         "'Germination' is the correct spelling.", "'Germination' सही वर्तनी है।"),
        ("Fill in the blank: The farmer is proficient ___ modern seed technology.",
         "रिक्त स्थान भरें: The farmer is proficient ___ modern seed technology.",
         ["in", "at", "on", "to"], ["in", "at", "on", "to"], 0,
         "The adjective 'proficient' takes the preposition 'in'.", "'Proficient' के साथ 'in' प्रीपोजिशन आता है।"),
        ("Select the synonym of 'DORMANT':", "'DORMANT' का पर्यायवाची शब्द चुनें:",
         ["Inactive", "Vigorous", "Rapid", "Fertile"], ["Inactive (निष्क्रिय)", "Vigorous", "Rapid", "Fertile"], 0,
         "Dormant means temporarily inactive or resting.", "Dormant का अर्थ निष्क्रिय या सुषुप्त होता है।"),
        ("Select the antonym of 'ARID':", "'ARID' का विलोम शब्द चुनें:",
         ["Humid", "Dry", "Barren", "Parched"], ["Humid (आर्द्र)", "Dry", "Barren", "Parched"], 0,
         "Arid means extremely dry; its antonym is humid/moist.", "Arid (शुष्क) का विलोम Humid (आर्द्र) है।"),
        ("Identify the grammatically correct sentence:", "व्याकरण की दृष्टि से शुद्ध वाक्य चुनें:",
         ["Neither of the seeds has germinated.", "Neither of the seeds have germinated.", "Neither of the seed are germinated.", "Neither seeds were germinate."],
         ["Neither of the seeds has germinated.", "Neither of the seeds have germinated.", "Neither of the seed are germinated.", "Neither seeds were germinate."], 0,
         "'Neither of + plural noun' takes a singular verb ('has').", "'Neither of' के साथ एकवचन क्रिया ('has') प्रयुक्त होती है।"),
        ("What does the idiom 'Once in a blue moon' mean?", "मुहावरे 'Once in a blue moon' का क्या अर्थ है?",
         ["Very rarely", "Every month", "Very quickly", "In bright sunlight"],
         ["बहुत कम / दुर्लभ", "हर महीने", "बहुत तेजी से", "तेज धूप में"], 0,
         "'Once in a blue moon' means an event that happens very rarely.", "इसका अर्थ अत्यंत दुर्लभ घटना होता है।"),
        ("Fill in the blank: Good quality seeds are essential ___ higher crop yield.",
         "रिक्त स्थान भरें: Good quality seeds are essential ___ higher crop yield.",
         ["for", "by", "from", "into"], ["for", "by", "from", "into"], 0,
         "'Essential for' expresses necessity for an outcome.", "'Essential' के साथ 'for' का प्रयोग होता है।"),
        ("Choose the passive voice of: 'Farmers sow wheat in November.'", "Passive voice चुनें: 'Farmers sow wheat in November.'",
         ["Wheat is sown by farmers in November.", "Wheat was sown by farmers in November.", "Wheat is sowing by farmers.", "Wheat has been sow by farmers."],
         ["Wheat is sown by farmers in November.", "Wheat was sown by farmers in November.", "Wheat is sowing by farmers.", "Wheat has been sow by farmers."], 0,
         "Simple present active converts to 'is/are + V3 (sown)'.", "Simple Present का Passive 'is + V3 (sown)' होता है।"),
    ]
    for item in eng_qs:
        bank["english"].append(q_obj("Part II · English", *item))

    # 5. Static GK & Indian Economy
    gk_qs = [
        ("Where is the headquarters of ICAR (Indian Council of Agricultural Research) located?", "भारतीय कृषि अनुसंधान परिषद (ICAR) का मुख्यालय कहाँ स्थित है?",
         ["New Delhi", "Hyderabad", "Bengaluru", "Karnal"], ["नई दिल्ली", "हैदराबाद", "बेंगलुरु", "करनाल"], 0,
         "ICAR (established 16 July 1929) is headquartered at Krishi Bhavan, New Delhi.",
         "ICAR (स्थापना 16 जुलाई 1929) का मुख्यालय नई दिल्ली में है।"),
        ("Which state is the largest producer of Wheat in India?", "भारत में गेहूँ का सर्वाधिक उत्पादन करने वाला राज्य कौन सा है?",
         ["Uttar Pradesh", "Punjab", "Haryana", "Bihar"], ["उत्तर प्रदेश", "पंजाब", "हरियाणा", "बिहार"], 0,
         "Uttar Pradesh leads India in total wheat production; Punjab leads in productivity (yield/ha).",
         "उत्तर प्रदेश कुल गेहूँ उत्पादन में प्रथम है जबकि पंजाब उत्पादकता में प्रथम है।"),
        ("Who is revered as the 'Father of the Green Revolution in India'?", "भारत में 'हरित क्रांति के जनक' किसे कहा जाता है?",
         ["Dr. M.S. Swaminathan", "Dr. Verghese Kurien", "Dr. B.P. Pal", "Dr. Norman Borlaug"],
         ["डॉ. एम.एस. स्वामीनाथन", "डॉ. वर्गीज कुरियन", "डॉ. बी.पी. पाल", "डॉ. नॉर्मन बोरलॉग"], 0,
         "Dr. M.S. Swaminathan (Bharat Ratna) spearheaded India's Green Revolution.",
         "भारत रत्न डॉ. एम.एस. स्वामीनाथन भारत में हरित क्रांति के जनक हैं।"),
        ("The headquarters of National Seeds Corporation (NSC) is located in:", "राष्ट्रीय बीज निगम (NSC) का मुख्यालय कहाँ स्थित है?",
         ["New Delhi (Beej Bhavan)", "Mumbai", "Lucknow", "Jaipur"], ["नई दिल्ली (बीज भवन)", "मुंबई", "लखनऊ", "जयपुर"], 0,
         "NSC head office is at Beej Bhavan, Pusa Complex, New Delhi.",
         "NSC का मुख्यालय बीज भवन, पूसा कॉम्प्लेक्स, नई दिल्ली में स्थित है।"),
        ("Which Indian river is known as the 'Sorrow of Bihar'?", "किस भारतीय नदी को 'बिहार का शोक' कहा जाता है?",
         ["Kosi", "Damodar", "Ganga", "Son"], ["कोसी", "दामोदर", "गंगा", "सोन"], 0,
         "Kosi river frequently shifts its course causing severe floods in north Bihar.",
         "कोसी नदी मार्ग बदलने व बाढ़ के कारण बिहार का शोक कहलाती है।"),
        ("Operation Flood (White Revolution) in India was led by:", "भारत में ऑपरेशन फ्लड (श्वेत क्रांति) का नेतृत्व किसने किया?",
         ["Dr. Verghese Kurien", "Dr. M.S. Swaminathan", "Dr. Hiralal Chaudhuri", "Sam Pitroda"],
         ["डॉ. वर्गीज कुरियन", "डॉ. एम.एस. स्वामीनाथन", "डॉ. हीरालाल चौधरी", "सैम पित्रोदा"], 0,
         "Dr. Verghese Kurien made India the world's largest milk producer.",
         "डॉ. वर्गीज कुरियन को भारत में श्वेत क्रांति का जनक कहा जाता है।"),
        ("The Central Rice Research Institute (NRRI) is located at:", "राष्ट्रीय चावल अनुसंधान संस्थान (NRRI) कहाँ स्थित है?",
         ["Cuttack, Odisha", "Coimbatore", "Jodhpur", "Shimla"], ["कटक, ओडिशा", "कोयंबटूर", "जोधपुर", "शिमला"], 0,
         "ICAR-National Rice Research Institute (NRRI) is located in Cuttack, Odisha.",
         "राष्ट्रीय चावल अनुसंधान संस्थान कटक, ओडिशा में स्थित है।"),
        ("Which Article of the Indian Constitution deals with the Finance Commission?", "भारतीय संविधान का कौन सा अनुच्छेद वित्त आयोग से संबंधित है?",
         ["Article 280", "Article 324", "Article 110", "Article 356"],
         ["अनुच्छेद 280", "अनुच्छेद 324", "अनुच्छेद 110", "अनुच्छेद 356"], 0,
         "Article 280 provides for the Finance Commission constituted every 5 years.",
         "अनुच्छेद 280 के अंतर्गत राष्ट्रपति द्वारा वित्त आयोग का गठन किया जाता है।"),
    ]
    for item in gk_qs:
        bank["gk"].append(q_obj("Part II · Static GK", *item))

    # 6. Agriculture Current Affairs & Schemes
    ca_qs = [
        ("Under PM-KISAN scheme, eligible farmer families receive annual direct income support of:", "पीएम-किसान योजना के अंतर्गत पात्र किसान परिवारों को प्रति वर्ष कितनी सहायता राशि मिलती है?",
         ["₹6,000 in 3 installments", "₹10,000 in 2 installments", "₹4,000 in 4 installments", "₹12,000 in 1 installment"],
         ["₹6,000 (3 किस्तों में)", "₹10,000 (2 किस्तों में)", "₹4,000 (4 किस्तों में)", "₹12,000 (1 किस्त में)"], 0,
         "PM-KISAN provides ₹6,000/year in three equal installments of ₹2,000 via DBT.",
         "पीएम-किसान में ₹2,000 की तीन किस्तों में प्रति वर्ष ₹6,000 सीधे खाते में मिलते हैं।"),
        ("Under Pradhan Mantri Fasal Bima Yojana (PMFBY), the uniform farmer premium for Kharif crops is:", "प्रधानमंत्री फसल बीमा योजना (PMFBY) में खरीफ फसलों हेतु किसान प्रीमियम दर कितनी है?",
         ["2.0%", "1.5%", "5.0%", "3.5%"], ["2.0%", "1.5%", "5.0%", "3.5%"], 0,
         "PMFBY caps farmer premium at 2% for Kharif, 1.5% for Rabi, and 5% for commercial/horticultural crops.",
         "PMFBY में खरीफ हेतु 2%, रबी हेतु 1.5% और बागवानी फसलों हेतु 5% प्रीमियम है।"),
        ("Which digital portal tracks seed traceability from Breeder to Certified seed in India?", "भारत में प्रजनक से प्रमाणित बीज तक ट्रेसेबिलिटी हेतु कौन सा डिजिटल पोर्टल है?",
         ["SATHI Portal", "e-NAM Portal", "PM-KUSUM", "BHIM Portal"],
         ["साथी (SATHI) पोर्टल", "ई-नाम पोर्टल", "पीएम-कुसुम", "भीम पोर्टल"], 0,
         "SATHI (Seed Traceability, Authentication and Holistic Inventory) ensures QR-verified seed quality.",
         "SATHI पोर्टल क्यूआर कोड द्वारा बीज की शुद्धता और ट्रेसेबिलिटी सुनिश्चित करता है।"),
        ("Soil Health Card (SHC) scheme was launched in 2015 from which state?", "मृदा स्वास्थ्य कार्ड (SHC) योजना 2015 में किस राज्य से शुरू की गई थी?",
         ["Rajasthan (Suratgarh)", "Gujarat", "Punjab", "Madhya Pradesh"],
         ["राजस्थान (सूरतगढ़)", "गुजरात", "पंजाब", "मध्य प्रदेश"], 0,
         "Launched on 19 Feb 2015 at Suratgarh, Rajasthan; evaluates 12 soil parameters.",
         "19 फरवरी 2015 को सूरतगढ़ (राजस्थान) से शुरू हुई; यह 12 मृदा मानकों की जाँच करती है।"),
        ("PM-KUSUM scheme focuses primarily on promoting which technology in agriculture?", "पीएम-कुसुम योजना कृषि में मुख्यतः किस तकनीक को बढ़ावा देती है?",
         ["Solar irrigation pumps", "Drone spraying", "Cold chain warehouses", "Organic certification"],
         ["सौर सिंचाई पंप", "ड्रोन छिड़काव", "कोल्ड स्टोरेज", "जैविक प्रमाणीकरण"], 0,
         "PM-KUSUM promotes standalone solar pumps and solarization of grid-connected agriculture feeders.",
         "पीएम-कुसुम किसानों को सौर ऊर्जा सिंचाई पंप उपलब्ध कराने की योजना है।"),
        ("National Agriculture Market (e-NAM) was launched in April 2016 as a:", "राष्ट्रीय कृषि बाजार (e-NAM) अप्रैल 2016 में किस रूप में शुरू किया गया?",
         ["Pan-India electronic trading portal", "Crop insurance portal", "Seed certification lab", "Weather satellite"],
         ["अखिल भारतीय इलेक्ट्रॉनिक ट्रेडिंग पोर्टल", "फसल बीमा पोर्टल", "बीज प्रयोगशाला", "मौसम उपग्रह"], 0,
         "e-NAM networks existing APMC mandis into a unified national agricultural market.",
         "e-NAM देश की APMC मंडियों को एकीकृत ऑनलाइन बाजार से जोड़ता है।"),
        ("The International Year of Millets (Shree Anna) was celebrated globally in:", "अंतर्राष्ट्रीय मोटा अनाज वर्ष (श्री अन्न) विश्व स्तर पर किस वर्ष मनाया गया?",
         ["2023", "2021", "2025", "2020"], ["2023", "2021", "2025", "2020"], 0,
         "UN declared 2023 as the International Year of Millets on India's proposal.",
         "भारत के प्रस्ताव पर संयुक्त राष्ट्र ने 2023 को अंतर्राष्ट्रीय मिलेट वर्ष घोषित किया।"),
        ("Kisan Credit Card (KCC) scheme was introduced in 1998 based on the committee of:", "किसान क्रेडिट कार्ड (KCC) योजना 1998 में किस समिति की सिफारिश पर शुरू हुई?",
         ["R.V. Gupta Committee", "Swaminathan Committee", "Ashok Dalwai Committee", "Shanta Kumar Committee"],
         ["आर.वी. गुप्ता समिति", "स्वामीनाथन समिति", "अशोक दलवई समिति", "शांता कुमार समिति"], 0,
         "KCC was introduced in August 1998 by NABARD on R.V. Gupta Committee recommendations.",
         "आर.वी. गुप्ता समिति की सिफारिश पर अगस्त 1998 में KCC योजना प्रारंभ हुई।"),
    ]
    for item in ca_qs:
        bank["ca"].append(q_obj("Part II · Agri Current Affairs", *item))

    return bank


def sample_unique(pool: List[Dict], count: int, rng: random.Random) -> List[Dict]:
    """Deterministically sample `count` unique questions from pool."""
    if len(pool) >= count:
        return rng.sample(pool, count)
    # Should not happen because combined pools exceed max single-test count
    out = list(pool)
    rng.shuffle(out)
    while len(out) < count:
        out.append(rng.choice(pool))
    return out[:count]


def main() -> None:
    sched = json.loads((REPO_ROOT / "schedule" / "59_day_nsc_master_schedule.json").read_text(encoding="utf-8"))
    p1_bank = build_part1_bank()
    p2_bank = build_part2_bank()

    all_p1 = [q for lst in p1_bank.values() for q in lst]
    all_p2 = [q for lst in p2_bank.values() for q in lst]
    print(f"Master Bank Ready: Part I = {len(all_p1)} unique bilingual Qs | Part II = {len(all_p2)} unique bilingual Qs")

    # Map Days 1-30 Part I primary subject domain
    day_p1_domain = {
        1: "seed", 2: "seed", 3: "seed", 4: "seed", 5: "seed", 6: "seed",
        7: "agronomy", 8: "agronomy", 9: "agronomy", 10: "agronomy", 11: "agronomy", 12: "agronomy", 13: "agronomy",
        14: "soil", 15: "soil", 16: "soil",
        17: "gpb", 18: "gpb", 19: "gpb",
        20: "physio", 21: "physio",
        22: "patho", 23: "patho",
        24: "ento", 25: "ento",
        26: "hort", 27: "hort",
        28: "econ_ext_eng", 29: "econ_ext_eng", 30: "econ_ext_eng",
    }
    day_p2_domain = {
        1: "reasoning", 2: "quant", 3: "msoffice", 4: "english", 5: "ca",
        6: "reasoning", 7: "quant", 8: "msoffice", 9: "english", 10: "gk",
        11: "reasoning", 12: "quant", 13: "msoffice", 14: "english", 15: "ca",
        21: "reasoning", 22: "msoffice", 23: "english", 24: "ca", 25: "gk",
    }

    tests_dir = REPO_ROOT / "content" / "tests"
    html_dir = REPO_ROOT / "content" / "html"
    tests_dir.mkdir(parents=True, exist_ok=True)
    html_dir.mkdir(parents=True, exist_ok=True)

    total_files = 0
    total_qs = 0

    def emit(day_obj: Dict, test_key: str, title: str, qs: List[Dict], duration_secs: int) -> None:
        nonlocal total_files, total_qs
        day_tag = f"day{day_obj['day']:02d}"
        payload = {
            "batch": "NSC 2026-27 Trainee Agriculture",
            "brand": "AGRI QUIZ WORLD · By Satyam Sir & Team",
            "day": day_obj["day"],
            "date": day_obj["date"],
            "phase": day_obj["phase"],
            "test_key": test_key,
            "title": title,
            "marking": "+1 / -0.25",
            "duration_seconds": duration_secs,
            "questions": qs,
        }
        (tests_dir / f"{day_tag}_{test_key}.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        generate_nsc_cbt_html(payload, html_dir / f"{day_tag}_{test_key}.html")
        total_files += 1
        total_qs += len(qs)

    for d in sched["days"]:
        day = d["day"]
        rng = random.Random(20261222 + day * 97)

        if day <= 30:
            dom1 = day_p1_domain[day]
            prim1 = p1_bank[dom1]
            # test1: 25 Qs Part I (prioritize day's domain + top-up from Seed Science & general Part I)
            rem1 = [q for q in all_p1 if q not in prim1]
            q1 = sample_unique(prim1, min(len(prim1), 15), rng) + sample_unique(rem1, max(0, 25 - min(len(prim1), 15)), rng)
            rng.shuffle(q1)
            emit(d, "test1", f"Day {day:02d} Part I Test — {d['slot_0930'].replace('Part I Note PDF: ', '')}", q1[:25], 25 * 54)

            # test2: 20 Qs Part II
            dom2 = day_p2_domain.get(day)
            if dom2:
                prim2 = p2_bank[dom2]
                rem2 = [q for q in all_p2 if q not in prim2]
                q2 = sample_unique(prim2, min(len(prim2), 10), rng) + sample_unique(rem2, max(0, 20 - min(len(prim2), 10)), rng)
            else:
                q2 = sample_unique(all_p2, 20, rng)
            rng.shuffle(q2)
            emit(d, "test2", f"Day {day:02d} Part II Aptitude Test — {d['slot_1430'].replace('Part II Capsule PDF: ', '')}", q2[:20], 20 * 60)

            # test3: 30 Qs Combined (20 Part I + 10 Part II)
            q3 = sample_unique(all_p1, 20, rng) + sample_unique(all_p2, 10, rng)
            emit(d, "test3", f"Day {day:02d} Combined Revision Test (20 Part I + 10 Part II)", q3, 30 * 54)

        elif day <= 40:
            set_no = day - 30
            # pyq1: 70 Qs Part I PYQ & Seed-Tech Mega
            q_pyq1 = sample_unique(p1_bank["seed"], 30, rng) + sample_unique([q for q in all_p1 if q not in p1_bank["seed"]], 40, rng)
            rng.shuffle(q_pyq1)
            emit(d, "pyq1", f"NSC PYQ & Seed-Tech Mega Set {set_no}A (70 Qs · Part I)", q_pyq1, 60 * 60)

            # pyq2: 50 Qs Part II Mega
            q_pyq2 = sample_unique(all_p2, 50, rng)
            emit(d, "pyq2", f"NSC Part II Aptitude + Agri CA Mega Set {set_no}B (50 Qs)", q_pyq2, 45 * 60)

            # rapid3: 30 Qs Live Rapid Quiz
            q_rap3 = sample_unique(all_p1, 21, rng) + sample_unique(all_p2, 9, rng)
            emit(d, "rapid3", f"NSC High-Yield Rapid Live Quiz {set_no}C (30 Qs)", q_rap3, 25 * 60)

        elif day <= 50:
            drill_no = day - 40
            # sec1: 70 Qs Part I Timed (60 Min)
            emit(d, "sec1", f"Part I Timed Sectional Drill #{drill_no:02d} (70 Qs · 60 Min)", sample_unique(all_p1, 70, rng), 60 * 60)
            # boost2: 25 Qs Accuracy Booster
            emit(d, "boost2", f"Accuracy Booster Live Quiz #{drill_no:02d} (25 Qs)", sample_unique(all_p1, 18, rng) + sample_unique(all_p2, 7, rng), 20 * 60)
            # sec3: 30 Qs Part II Timed (30 Min — 5 each from 6 official NSC sections)
            q_sec3 = []
            for sec_k in ["reasoning", "quant", "msoffice", "english", "gk", "ca"]:
                q_sec3.extend(sample_unique(p2_bank[sec_k], 5, rng))
            emit(d, "sec3", f"Part II Timed Sectional Drill #{drill_no:02d} (30 Qs · 30 Min)", q_sec3, 30 * 60)
            # mix4: 25 Qs Mixed Challenge
            emit(d, "mix4", f"Daily Mixed Challenge #{drill_no:02d} (25 Qs)", sample_unique(all_p1, 17, rng) + sample_unique(all_p2, 8, rng), 20 * 60)

        else:
            mock_a = (day - 51) * 2 + 1
            mock_b = mock_a + 1
            for mk_key, mk_num in [("mock1", mock_a), ("mock2", mock_b)]:
                q_p1 = sample_unique(all_p1, 70, rng)
                q_p2 = []
                for sec_k in ["reasoning", "quant", "msoffice", "english", "gk", "ca"]:
                    q_p2.extend(sample_unique(p2_bank[sec_k], 5, rng))
                emit(d, mk_key, f"Full-Length NSC Mock #{mk_num:02d} (100 Qs: 70 Agri + 30 Aptitude · 90 Min)", q_p1 + q_p2, 90 * 60)

    print(f"SUCCESS: Generated {total_files} Bilingual Test JSONs + {total_files} Interactive HTML CBTs ({total_qs:,} total Qs)!")


if __name__ == "__main__":
    main()
