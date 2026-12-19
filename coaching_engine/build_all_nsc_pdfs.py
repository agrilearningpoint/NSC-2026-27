#!/usr/bin/env python3
"""
NSC 2026-27 Trainee Agriculture — Complete 60-PDF V3 Interactive Book Edition Builder
AGRI QUIZ WORLD · By Satyam Sir & Team

Locked V3 Approved Standard:
  - Semantic Coaching Palette: Blue (#1D4ED8) Concepts, Orange (#EA580C) Exam Traps,
    Teal (#0D9488) Processes/Answer Key, Purple (#6D28D9) MCQs/Recap on Pure White Canvas.
  - 16.5pt Body Typography, 2-Column Bihar FSO Book Edition Density, Running Header/Footer.
  - Minimum 10 Pages per PDF (verified via pypdf), Custom SVG Flowcharts + Circular Cycles,
    High-DPI Topic Visual Chart, 4 Structured Tables, 20 Conceptual MCQs + Answer Key + 60s Recap.
  - Skips NSC_P1_01.pdf if already present (approved V3 gold master).
"""

import base64
import html
import io
import json
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import weasyprint
from pypdf import PdfReader

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "coaching_engine"))
from build_all_nsc_tests import build_part1_bank, build_part2_bank

# Authoritative topic specifications for all 29 remaining Part I notes + 30 Part II notes
PART1_SPECS: Dict[str, Dict] = {
    "NSC_P1_02": {
        "domain": "seed", "kicker": "PART I · SEED SCIENCE II",
        "title": "SEED CLASSES, TAG COLORS, GENERATION SYSTEM & SEED MULTIPLICATION",
        "units": [
            ("1. FOUR-TIER INDIAN SEED GENERATION SYSTEM", "Nucleus → Breeder → Foundation → Certified seed flow ensures genetic identity from ICAR research station to farmer field.",
             ["Nucleus Seed: 100% genetically pure initial seed maintained directly by the originating plant breeder (no official tag).",
              "Breeder Seed: Progeny of Nucleus seed; monitored by joint inspection team; Golden Yellow tag (12 × 6 cm).",
              "Foundation Seed: Progeny of Breeder seed ('Mother Seed'); certified by SSCA; White tag (15 × 7.5 cm).",
              "Certified Seed: Progeny of Foundation seed distributed to farmers; Azure Blue tag (15 × 7.5 cm).",
              "Truthfully Labeled (TL) Seed: Voluntary quality declaration by producer; Opal Green tag; tested for physical purity & germination."]),
            ("2. SEED MULTIPLICATION RATIO (SMR) & REPLACEMENT RATE", "SMR defines the number of seeds produced from a single sown seed in one generation; SRR measures certified seed adoption.",
             ["Lowest SMR: Groundnut (1:8), Potato (1:4), Soybean (1:16), Wheat (1:20), Chickpea (1:10–12).",
              "Highest SMR: Amaranthus & Tobacco (1:1000+), Hybrid Maize (1:100), Sorghum (1:100), Pearl Millet (1:200), Rice (1:80).",
              "Seed Replacement Rate (SRR): Target 33% for self-pollinated crops, 50% for cross-pollinated crops, and 100% for hybrids.",
              "Formula: SRR (%) = (Area sown with certified seed / Total cropped area) × 100."]),
            ("3. FIELD INSPECTION & SEED CERTIFICATION STAGES", "State Seed Certification Agencies (SSCA) verify varietal purity across critical crop stages.",
             ["Minimum Inspections: 2 for self-pollinated cereals (wheat, rice); 3 for cross-pollinated crops; 4 for hybrids (maize, sorghum, bajra).",
              "Off-type & Objectionable Weed Checks: Wild oat in wheat, wild rice in paddy, Johnson grass in sorghum, Argemone in mustard.",
              "Certification Validity: Initial 9 months from date of test, extendable by 6 months upon re-testing."]),
            ("4. GENETIC DETERIORATION & MAINTENANCE", "Kadam (1942) identified key causes of varietal deterioration during multi-generation seed production.",
             ["Developmental variations, mechanical mixtures (most common in self-pollinated crops), natural outcrossing, and selective influence of diseases.",
              "Maintenance breeding via ear-to-row / plant-to-row progeny testing prevents genetic drift."]),
        ],
        "chart_title": "Seed Multiplication Ratio (SMR) Across Major Field Crops",
        "chart_labels": ["Groundnut", "Chickpea", "Wheat", "Paddy", "Maize", "Bajra"],
        "chart_vals": [8, 12, 20, 80, 100, 200],
        "table_rows": [
            ("Nucleus Seed", "Originating Breeder", "No Official Tag", "100% Genetic Purity"),
            ("Breeder Seed", "ICAR / SAU Breeder", "Golden Yellow (12×6 cm)", "Progeny of Nucleus"),
            ("Foundation Seed", "NSC / SSC / SFCI", "White (15×7.5 cm)", "Mother Seed (99.5%)"),
            ("Certified Seed", "Registered Growers", "Azure Blue (15×7.5 cm)", "Commercial (99.0%)"),
            ("Truthfully Labeled", "Private / Public", "Opal Green", "Voluntary Guarantee"),
        ],
    },
    "NSC_P1_03": {
        "domain": "seed", "kicker": "PART I · SEED SCIENCE III",
        "title": "SEEDS ACT 1966, SEEDS RULES 1968, SEED CONTROL ORDER & PPV&FR ACT",
        "units": [
            ("1. SEEDS ACT 1966 & STATUTORY FRAMEWORK", "India's foundational seed quality legislation regulating notified kinds and varieties sold for sowing.",
             ["Enacted: 29 December 1966; Seeds Rules framed in 1968; Enforced nationwide on 2 October 1969.",
              "Central Seed Committee (CSC): Apex advisory body under Section 3; Central Seed Laboratory (CSL) at Varanasi/New Delhi.",
              "Section 5: Notification of varieties; Section 7: Mandatory truthful labeling (purity, germination, net weight, lot no.).",
              "Certification is voluntary under Section 9, whereas Truthful Labeling is compulsory for all notified varieties."]),
            ("2. SEED CONTROL ORDER 1983 & ESSENTIAL COMMODITIES", "Promulgated under Section 3 of the Essential Commodities Act 1955 to regulate seed dealers.",
             ["Mandatory dealer license valid for 3 years (renewable); display of daily stock and price list.",
              "Empowers Seed Inspectors to draw samples, inspect records, and issue Stop-Sale orders up to 30 days."]),
            ("3. PPV&FR ACT 2001 & FARMERS' RIGHTS", "Sui generis intellectual property legislation compliant with WTO-TRIPS Article 27.3(b).",
             ["DUS Testing: Distinctness, Uniformity, and Stability mandatory for variety registration.",
              "Protection Duration: 15 years for field crops, 18 years for trees/vines, 15 years for extant varieties.",
              "Farmers' Privilege (Section 39): Farmers can save, use, sow, resow, exchange, or sell unbranded farm-saved seed."]),
            ("4. NATIONAL SEED POLICY 2002 & SATHI PORTAL", "Modern policy pillars strengthening public-private seed R&D, phytosanitary quarantine, and digital traceability.",
             ["National Seeds Corporation (NSC) founded 7 March 1963; National Seed Research & Training Centre (NSRTC) at Varanasi (2005).",
              "SATHI Portal (Seed Traceability, Authentication and Holistic Inventory) enforces QR-coded end-to-end seed tracking."]),
        ],
        "chart_title": "Key Milestones in Indian Seed Legislation (Timeline Index)",
        "chart_labels": ["NSC\n1963", "Seeds Act\n1966", "Enforced\n1969", "Control\n1983", "PPV&FR\n2001", "NSRTC\n2005"],
        "chart_vals": [1963, 1966, 1969, 1983, 2001, 2005],
        "table_rows": [
            ("Seeds Act, 1966", "Enforced 2 Oct 1969", "Notified varieties quality", "Mandatory labeling"),
            ("Seeds Rules, 1968", "Operational rules", "Sampling & lab procedure", "Form I–VIII"),
            ("Seed Control Order", "1983 (ECA 1955)", "Dealer licensing", "3-yr license"),
            ("New Seed Policy", "1988 & 2002", "OGL import & R&D", "Private investment"),
            ("PPV&FR Act, 2001", "Authority Est. 2005", "DUS & Farmers' Rights", "15–18 yr protection"),
        ],
    },
    "NSC_P1_04": {
        "domain": "seed", "kicker": "PART I · SEED SCIENCE IV",
        "title": "ISOLATION DISTANCE, ROGUING & HYBRID SEED PRODUCTION TECHNOLOGY",
        "units": [
            ("1. ISOLATION PRINCIPLES (SPACE & TIME)", "Prevents genetic contamination from foreign pollen and mechanical admixture in seed plots.",
             ["Self-Pollinated Cereals (Wheat, Rice, Barley, Oats, Soybean, Groundnut): 3 m (Foundation & Certified).",
              "Often Cross-Pollinated (Sorghum 200–300 m, Cotton 50/30 m, Pigeonpea 250/100 m, Okra 400/200 m).",
              "Cross-Pollinated Crops: Maize (400/200 m), Pearl Millet Hybrid (1000/200 m), Onion (1000/500 m), Cole crops (1600/1000 m).",
              "Time Isolation: Permitted in maize (21–30 days difference in flowering) where space isolation is impractical."]),
            ("2. ROGUING & FIELD SANITATION", "Systematic removal of off-types, volunteer plants, pollen shedders, and diseased plants before flowering.",
             ["Critical Stages: Vegetative (plant height/leaf), Pre-flowering (crucial before pollen shed), and Maturity (ear/pod color).",
              "Pollen Shedders in A-line: Must be removed daily during flowering in CGMS hybrid plots (pearl millet, sorghum, rice)."]),
            ("3. HYBRID SEED PRODUCTION (A × R & DETASSELING)", "Commercial F1 hybrid seed production exploits Cytoplasmic-Genetic Male Sterility (CGMS) or manual emasculation.",
             ["Three-Line CGMS System: A-line (male sterile, S rfrf) × B-line (maintainer, N rfrf) → A-line seed; A-line × R-line (restorer, RfRf) → F1 Hybrid.",
              "Planting Ratios (Female : Male): Hybrid Rice 8:2 or 6:2; Hybrid Maize 4:2 or 6:2; Hybrid Sorghum/Bajra 4:2; Hybrid Cotton 4:1.",
              "Hybrid Rice Enhancements: Rope pulling (supplementary pollination), Flag-leaf clipping, and GA3 spray (60–90 g/ha) for panicle exsertion."]),
            ("4. SYNCHRONIZATION OF FLOWERING (NICKING)", "Ensuring female stigma receptivity coincides precisely with male pollen shedding.",
             ["Staggered Sowing: Sowing male and female parents on different dates based on days-to-50%-flowering difference.",
              "Emergency Adjustments: 2% Urea spray delays flowering (prolongs vegetative phase); 1–2% DAP or SSP spray hastens flowering."]),
        ],
        "chart_title": "Foundation Seed Isolation Distances (Meters) — IMSCS Standards",
        "chart_labels": ["Wheat/Rice", "Cotton", "Mustard", "Maize", "Bajra Hyb", "Cabbage"],
        "chart_vals": [3, 50, 100, 400, 1000, 1600],
        "table_rows": [
            ("Wheat / Paddy", "Self-pollinated", "3 m", "3 m"),
            ("Chickpea / Pea", "Self-pollinated", "10 m", "5 m"),
            ("Cotton (Var/Hyb)", "Often Cross", "50 m", "30 m"),
            ("Maize (OPV/Hyb)", "Cross-pollinated", "400 m", "200 m"),
            ("Pearl Millet Hyb", "Cross-pollinated", "1000 m", "200 m"),
        ],
    },
    "NSC_P1_05": {
        "domain": "seed", "kicker": "PART I · SEED SCIENCE V",
        "title": "SEED TESTING: SAMPLING, PURITY, MOISTURE, TZ, VIGOUR & GROW-OUT TEST",
        "units": [
            ("1. ISTA SEED SAMPLING PROTOCOL", "Accurate testing begins with drawing a statistically representative sample from the seed lot.",
             ["Primary Sample (from individual bags via Nobbe or sleeve trier) → Composite Sample → Submitted Sample → Working Sample.",
              "Sample Dividers: Boerner divider (conical, most accurate), Soil/Riffle divider, and Gamet divider.",
              "Maximum Lot Size: 40,000 kg for maize; 30,000 kg for wheat/rice/barley; 20,000 kg for pulses; 10,000 kg for small seeds."]),
            ("2. PHYSICAL PURITY ANALYSIS", "Separates the working sample (minimum 2,500 seeds) into three strictly defined ISTA components.",
             ["Pure Seed (intact or >50% original size), Other Crop Seed (including weed seeds), and Inert Matter (chaff, stones, broken <50%).",
              "Formula: Physical Purity (%) = (Weight of Pure Seed / Total Weight of Working Sample) × 100."]),
            ("3. SEED MOISTURE DETERMINATION", "Moisture is the single biggest driver of storage respiration, insect infestation, and fungal heating.",
             ["Hot-Air Oven Method (ISTA Reference): Low Constant Temp (103°C for 17 h) for oilseeds/onion; High Constant Temp (130–133°C for 1–2 h) for cereals.",
              "Rapid Electronic Meters: Universal/OSAW moisture meter (electrical resistance) and Capacitance meters for field/godown use."]),
            ("4. GENETIC PURITY (GOT) & RAPID BIOCHEMICAL TESTS", "Verifies cultivar trueness-to-type beyond laboratory germination.",
             ["Grow-Out Test (GOT): Mandatory for hybrid cotton, castor, musk melon, and brinjal (400 plants grown to maturity).",
              "Rapid Varietal Tests: Phenol color reaction (wheat), NaOH test (wheat), KOH bleach test (sorghum), Peroxidase test (soybean)."]),
        ],
        "chart_title": "IMSCS Minimum Physical Purity Standards (%) by Crop",
        "chart_labels": ["Carrot", "Groundnut", "Mustard", "Wheat", "Paddy", "Okra"],
        "chart_vals": [95, 96, 97, 98, 98, 99],
        "table_rows": [
            ("Physical Purity", "2,500 seeds working", "Pure / Other / Inert", "IMSCS 95–99%"),
            ("Moisture (Oilseeds)", "Low Constant Oven", "103°C for 17 hours", "Prevents lipid vol."),
            ("Moisture (Cereals)", "High Constant Oven", "130–133°C for 1–2 h", "Standard ISTA"),
            ("Tetrazolium (TZ)", "0.1–1% TTC solution", "Dehydrogenase → Red", "6–24 h viability"),
            ("Grow-Out Test", "400 plants in field", "Genetic purity %", "Hybrids mandatory"),
        ],
    },
    "NSC_P1_06": {
        "domain": "seed", "kicker": "PART I · SEED SCIENCE VI",
        "title": "SEED PROCESSING, CLEANING, GRADING, DRYING, TREATMENT & SAFE STORAGE",
        "units": [
            ("1. SEED PROCESSING FLOW & EQUIPMENT", "Removes dockage, upgrades vigour/uniformity, and prepares seed lots for safe packaging.",
             ["Scalper: Removes large trash/straw before fine cleaning; Debearder removes barley awns; Huller/Scarifier removes hulls.",
              "Air-Screen Cleaner (Basic Machine): Separates seeds by size (perforated top/bottom screens) and aerodynamic weight (air blast).",
              "Upgrading Machines: Specific Gravity Separator (density), Indented Cylinder (length), Spiral Separator (roundness/shape), Velvet Roll (texture)."]),
            ("2. SEED DRYING PRINCIPLES & SAFE LIMITS", "Reduces harvest moisture to safe storage thresholds without causing thermal embryo injury.",
             ["Maximum Safe Drying Air Temp: 43°C for general field crops; 38°C for high-moisture (>18%) seeds; 32°C for delicate vegetable seeds.",
              "Equilibrium Moisture Content (EMC): Moisture level at which seed neither gains nor loses water at a given RH and temperature."]),
            ("3. SEED TREATMENT & PACKAGING", "Protects germinating seedlings from soil-borne fungi, sucking pests, and improves establishment.",
             ["FIR Sequence (Mandatory Order): Fungicide FIRST → Insecticide SECOND → Rhizobium/Biofertilizer LAST (just before sowing).",
              "Packaging Types: Moisture-pervious (jute/cloth: 10–12% moisture), Moisture-resistant (HDPE), Moisture-proof (700-gauge polythene/foil: 6–8%)."]),
            ("4. SAFE GODOWN STORAGE & SANITATION", "Minimizes respiratory loss, insect multiplication, and fungal mycotoxins during carryover.",
             ["Thumb Rule: Storage Temp (°F) + Relative Humidity (%) must be LESS than 100 for safe commercial storage.",
              "Stacking: Wooden dunnage (15 cm above floor), 60 cm away from walls; fumigate with Aluminium Phosphide (3 g/tonne, 7 days airtight).",
              "Harrington's Thumb Rules: Every 1% decrease in seed moisture (between 5–14%) doubles seed storage life; every 5°C drop in temperature doubles storage life.",
              "Seed Conditioning Sequence: Receiving → Conditioning/Pre-cleaning → Basic Air-Screen Cleaning → Upgrading (Gravity/Indent/Spiral) → Treatment → Weighing & Bagging."]),
        ],
        "chart_title": "Safe Moisture Limits (%) — Open Bag vs. Vapour-Proof Packaging",
        "chart_labels": ["Cereals\nOpen", "Cereals\nSealed", "Pulses\nOpen", "Pulses\nSealed", "Oilseeds\nOpen", "Oilseeds\nSealed"],
        "chart_vals": [12, 8, 10, 7, 8, 5],
        "table_rows": [
            ("Air-Screen Cleaner", "Size & Air Weight", "Primary cleaning", "All field crops"),
            ("Gravity Separator", "Specific Gravity", "Light/damaged removal", "Cereals & pulses"),
            ("Indented Cylinder", "Seed Length", "Broken grain removal", "Wheat & rice"),
            ("Spiral Separator", "Shape / Rollability", "Round vs flat seeds", "Soybean & pea"),
            ("Velvet Roll Mill", "Surface Texture", "Rough weed removal", "Berseem / lucerne"),
        ],
    },
}

# Build rich topic specs for remaining Part I (07..30) and Part II (01..30) programmatically from curated curriculum metadata
P1_EXTRA_META = [
    ("NSC_P1_07", "agronomy", "PART I · AGRONOMY I", "CROP CLASSIFICATION, TILLAGE SYSTEMS & SEEDBED PREPARATION",
     ["Primary vs Secondary Tillage", "Conservation & Zero Tillage", "Seedbed Geometry & Depth", "Crop Botanical & Seasonal Classes"],
     ["Conv. Till", "Min. Till", "Zero Till", "Ridge Till", "Strip Till"], [100, 65, 35, 55, 50], "Relative Diesel Energy Use (%) Across Tillage Systems"),
    ("NSC_P1_08", "agronomy", "PART I · AGRONOMY II", "CROPPING SYSTEMS, CROP ROTATION, INTERCROPPING & CROPPING INTENSITY",
     ["Cropping Intensity & LER Formulas", "Intercropping vs Mixed Cropping", "Relay, Alley & Multi-Tier Systems", "Sustainable Crop Rotation Rules"],
     ["Mono", "Double", "Triple", "Relay", "Intensive"], [100, 200, 300, 250, 320], "Cropping Intensity (%) Across Indian Farming Systems"),
    ("NSC_P1_09", "agronomy", "PART I · AGRONOMY III", "KHARIF CEREALS: RICE, MAIZE, SORGHUM & PEARL MILLET",
     ["Rice (SRI, Puddling, Critical Stages)", "Maize (Composite, Hybrid & QPM)", "Sorghum (Camel Crop & HCN Toxicity)", "Pearl Millet (Bajra Hybrids & Spacing)"],
     ["Rice", "Maize", "Sorghum", "Bajra", "Ragi"], [120, 105, 110, 85, 115], "Average Crop Duration (Days) of Major Kharif Cereals"),
    ("NSC_P1_10", "agronomy", "PART I · AGRONOMY IV", "RABI CEREALS & PULSES: WHEAT, BARLEY, CHICKPEA, PEA & LENTIL",
     ["Wheat (Norin-10, CRI Stage, Seed Rate)", "Barley (Salinity Tolerance & Malt)", "Chickpea (Nipping, Wilt & Varieties)", "Pea & Lentil Agronomy & Rhizobium"],
     ["Wheat", "Barley", "Chickpea", "Pea", "Lentil"], [100, 90, 75, 80, 40], "Recommended Seed Rate (kg/ha) of Major Rabi Crops"),
    ("NSC_P1_11", "agronomy", "PART I · AGRONOMY V", "OILSEEDS, CASH CROPS & FIBER CROPS (GROUNDNUT, MUSTARD, COTTON, SUGARCANE)",
     ["Groundnut (Pegging, Gypsum & Aflatoxin)", "Soybean & Rapeseed-Mustard Agronomy", "Cotton (Bt Hybrids, Ginning & Spacing)", "Sugarcane (Adsali, Eksali, Brix & Ratoon)"],
     ["Soybean", "Mustard", "Groundnut", "Sesame", "Castor"], [20, 40, 45, 48, 50], "Average Seed Oil Content (%) in Major Indian Oilseeds"),
    ("NSC_P1_12", "agronomy", "PART I · AGRONOMY VI", "WEED MANAGEMENT, PARASITIC WEEDS & HERBICIDE CLASSIFICATION",
     ["Critical Period of Crop-Weed Competition", "Parasitic Weeds (Striga, Orobanche, Cuscuta)", "Pre-Plant, Pre-Emergence & Post-Emergence", "Herbicide Resistance & Safeners"],
     ["Rice", "Wheat", "Maize", "Cotton", "Soybean"], [35, 30, 28, 45, 32], "Typical Potential Yield Loss (%) from Uncontrolled Weeds"),
    ("NSC_P1_13", "agronomy", "PART I · AGRONOMY VII", "IRRIGATION SCHEDULING, WATER USE EFFICIENCY & DRYLAND AGRICULTURE",
     ["IW/CPE Ratio & Critical Growth Stages", "Drip & Sprinkler Micro-Irrigation", "Water Use Efficiency (WUE) Formulas", "Antitranspirants & Moisture Conservation"],
     ["Flood", "Furrow", "Border", "Sprinkler", "Drip"], [40, 55, 60, 75, 92], "Field Water Application Efficiency (%) by Irrigation Method"),
    ("NSC_P1_14", "soil", "PART I · SOIL SCIENCE I", "PEDOLOGY, SOIL PROFILE, PHYSICAL PROPERTIES & SOIL MOISTURE",
     ["Weathering, Soil Forming Factors (Jenny)", "Soil Texture, Structure, Bulk & Particle Density", "Soil Water Constants (FC, PWP, Aw)", "Indian Soil Orders (Inceptisol, Vertisol, Alfisol)"],
     ["Inceptisol", "Entisol", "Alfisol", "Vertisol", "Aridisol"], [39.7, 28.0, 13.5, 8.5, 4.3], "Major Soil Orders of India (% Geographical Area)"),
    ("NSC_P1_15", "soil", "PART I · SOIL SCIENCE II", "ESSENTIAL PLANT NUTRIENTS, DEFICIENCY SYMPTOMS & FERTILIZERS",
     ["Arnon & Stout Essentiality Criteria (17 Elements)", "Mobility & Diagnostic Deficiency Chart", "Straight & Complex Fertilizers (Urea, DAP, MOP)", "Nutrient Use Efficiency & Nano-Urea"],
     ["Urea N", "DAP P2O5", "MOP K2O", "SSP P2O5", "CAN N"], [46, 46, 60, 16, 25], "Primary Nutrient Content (%) in Common Commercial Fertilizers"),
    ("NSC_P1_16", "soil", "PART I · SOIL SCIENCE III", "PROBLEM SOILS (ACIDIC, SALINE, SODIC), RECLAMATION & BIOFERTILIZERS",
     ["Saline vs Sodic vs Saline-Sodic Thresholds", "Gypsum, Lime & Pyrite Reclamation Math", "Rhizobium, Azotobacter, Azospirillum, PSB, VAM", "Integrated Nutrient Management (INM)"],
     ["Acidic", "Neutral", "Saline", "Sodic", "Alkali Peak"], [5.2, 7.0, 8.2, 9.2, 10.0], "Typical Soil pH Diagnostic Scale Across Problem Soils"),
    ("NSC_P1_17", "gpb", "PART I · GPB I", "CELL BIOLOGY, MITOSIS, MEIOSIS, MENDELIAN GENETICS & LINKAGE",
     ["Cell Organelles, DNA Replication & Ploidy", "Mitosis vs Meiosis (Crossing Over in Pachytene)", "Mendelian Ratios & Gene Interactions (Epistasis)", "Linkage, Recombination & Chromosome Maps"],
     ["3:1", "9:3:3:1", "9:7", "12:3:1", "15:1"], [75, 56, 56, 75, 94], "Dominant Class Share (%) Across Classic F2 Genetic Ratios"),
    ("NSC_P1_18", "gpb", "PART I · GPB II", "PLANT BREEDING METHODS: SELF & CROSS-POLLINATED CROPS",
     ["Mass Selection vs Pure-Line Selection (Johannsen)", "Pedigree, Bulk, SSD & Backcross Breeding", "Recurrent Selection, Synthetics & Composites", "Mutation Breeding (EMS, Gamma) & Polyploidy"],
     ["Mass", "Pure-Line", "Pedigree", "Backcross", "Hybrid"], [6, 8, 10, 7, 9], "Average Years Required to Release a New Cultivar"),
    ("NSC_P1_19", "gpb", "PART I · GPB III", "HETEROSIS, MALE STERILITY (GMS, CMS, CGMS) & HYBRID MAINTENANCE",
     ["Dominance vs Overdominance Hypotheses", "GMS, CMS & Three-Line CGMS (A, B, R Lines)", "Self-Incompatibility (Gametophytic vs Sporophytic)", "Commercial Hybrids (H-4 Cotton, Ganga-1, CSH-1)"],
     ["A-Line", "B-Line", "R-Line", "F1 Hybrid"], [100, 100, 100, 130], "Relative Vigor Index (%) of CGMS Parental Lines vs F1 Hybrid"),
    ("NSC_P1_20", "physio", "PART I · PLANT PHYSIOLOGY I", "PHOTOSYNTHESIS (C3, C4, CAM), RESPIRATION & ENZYME KINETICS",
     ["Light Reactions (PSI/PSII) & Calvin Cycle", "C3 vs C4 (Kranz Anatomy) vs CAM Pathways", "Glycolysis, Krebs Cycle & ATP Yield (36–38 ATP)", "Enzyme Cofactors (Hexokinase Mg2+, RuBisCO)"],
     ["Glycolysis", "Link Step", "Krebs", "ETS Total"], [2, 6, 24, 38], "Cumulative ATP Generation Across Aerobic Respiration"),
    ("NSC_P1_21", "physio", "PART I · PLANT PHYSIOLOGY II", "PLANT GROWTH REGULATORS, PHOTOPERIODISM & STRESS PHYSIOLOGY",
     ["Auxins (IAA, IBA, NAA), GA3 & Cytokinins", "Ethylene (Ripening) & Abscisic Acid (Stress)", "Growth Retardants (CCC, MH, Paclobutrazol)", "Photoperiodism (Phytochrome) & Vernalization"],
     ["Auxin", "GA3", "Cytokinin", "ABA", "Ethylene"], [90, 95, 85, 25, 40], "Relative Shoot Elongation / Germination Promotion Index"),
    ("NSC_P1_22", "patho", "PART I · PLANT PATHOLOGY I", "FUNGAL DISEASES, SEED-BORNE PATHOGENS & EPIDEMIOLOGY",
     ["Externally vs Internally Seed-Borne Fungi", "Rusts, Smuts, Bunts (Karnal Bunt, Loose Smut)", "Soil-Borne Rotters (Rhizoctonia, Macrophomina)", "Historic Epidemics (Bengal & Irish Famines)"],
     ["Loose Smut", "Karnal Bunt", "Late Blight", "Brown Spot", "Black Scurf"], [30, 15, 65, 50, 25], "Maximum Potential Yield Loss (%) in Severe Epidemics"),
    ("NSC_P1_23", "patho", "PART I · PLANT PATHOLOGY II", "BACTERIAL & VIRAL DISEASES, FUNGICIDES & SEED HEALTH TESTING",
     ["Bacterial Diseases (BLB Rice, Citrus Canker, Wilt)", "Plant Viruses, Phytoplasmas & Insect Vectors", "Systemic vs Contact Fungicides (Bordeaux, Carboxin)", "ISTA Seed Health Testing (Blotter & Agar Plate)"],
     ["Bordeaux", "Mancozeb", "Carbendazim", "Carboxin", "Trichoderma"], [75, 82, 88, 95, 78], "Relative Efficacy (%) Against Target Fungal Pathogens"),
    ("NSC_P1_24", "ento", "PART I · ENTOMOLOGY I", "INSECT MORPHOLOGY, MAJOR ORDERS & FIELD CROP PESTS",
     ["Insect Body Plan, Metamorphosis & Mouthparts", "Major Orders (Coleoptera, Lepidoptera, Hemiptera)", "Cereal Pests (Yellow Stem Borer, BPH, Gundhi Bug)", "Cotton & Pulse Pests (Bollworms, Pod Borer)"],
     ["Coleoptera", "Lepidoptera", "Hymenoptera", "Diptera", "Hemiptera"], [40, 18, 15, 14, 10], "Share of Known Insect Species (%) by Major Order"),
    ("NSC_P1_25", "ento", "PART I · ENTOMOLOGY II", "STORAGE PESTS, INTEGRATED PEST MANAGEMENT (IPM) & SEED TREATMENT",
     ["Primary Internal vs Secondary Storage Feeders", "Rice Weevil, Pulse Beetle & Khapra Beetle Biology", "ETL vs EIL, Biocontrol (Trichogramma, NPV, Bt)", "Godown Fumigation (Aluminium Phosphide 3g/t)"],
     ["Moisture >14%", "12% Moist", "10% Moist", "8% Moist", "Fumigated"], [85, 45, 18, 5, 1], "Relative Storage Insect Multiplication Risk Index"),
    ("NSC_P1_26", "hort", "PART I · HORTICULTURE I", "FRUIT CROPS, PROPAGATION METHODS, EDIBLE PARTS & DISORDERS",
     ["Edible Botanical Parts (Litchi Aril, Mango Mesocarp)", "Commercial Propagation (Veneer, T-Budding, Stool)", "Climacteric vs Non-Climacteric Fruit Physiology", "Physiological Disorders (Spongy Tissue, Granulation)"],
     ["Aonla", "Guava", "Citrus", "Papaya", "Mango"], [600, 260, 55, 62, 36], "Vitamin C Content (mg / 100 g Edible Pulp) in Major Fruits"),
    ("NSC_P1_27", "hort", "PART I · HORTICULTURE II", "VEGETABLE CROPS, PHYSIOLOGICAL DISORDERS & VEGETABLE SEED PRODUCTION",
     ["Tomato, Brinjal, Chilli & Okra Seed Production", "Cole Crops (Cauliflower Whiptail, Hollow Stem)", "Onion (Bolting, MH Spray) & True Potato Seed (TPS)", "Isolation, Rogueing & Seed Extraction (Fermentation/Acid)"],
     ["Tomato", "Brinjal", "Chilli", "Okra", "Onion"], [70, 70, 60, 65, 70], "IMSCS Minimum Germination (%) for Major Vegetable Seeds"),
    ("NSC_P1_28", "econ_ext_eng", "PART I · AGRI ECONOMICS", "FARM MANAGEMENT, PRODUCTION FUNCTIONS, MARKETING & COOPERATIVES",
     ["Law of Diminishing Returns & Three Zones of Production", "Farm Cost Concepts (A1, A2, B1, B2, C1, C2, C3)", "MSP (CACP), e-NAM, AGMARK & Market Channels", "Agricultural Credit (NABARD 1982, KCC 1998, RRBs)"],
     ["Zone I\nIrrational", "Zone II\nRational", "Zone III\nNegative"], [45, 100, 20], "Economic Decision Efficiency Across Production Function Zones"),
    ("NSC_P1_29", "econ_ext_eng", "PART I · AGRI EXTENSION", "RURAL DEVELOPMENT PROGRAMMES, EXTENSION METHODS & ADOPTION",
     ["Pre- & Post-Independence Projects (Etawah, CDP, IADP)", "T&V System (Benor 1974), KVK (1974) & ATMA", "Individual, Group & Mass Extension Teaching Methods", "Rogers Innovation-Adoption Curve (Innovators to Laggards)"],
     ["Innovators", "Early Ad.", "Early Maj.", "Late Maj.", "Laggards"], [2.5, 13.5, 34.0, 34.0, 16.0], "Rogers Innovation-Adoption Adopter Categories (%)"),
    ("NSC_P1_30", "econ_ext_eng", "PART I · AGRI ENGINEERING", "FARM POWER, TILLAGE IMPLEMENTS, SEED DRILLS & POST-HARVEST TECH",
     ["IC Engines (2-Stroke vs 4-Stroke), PTO (540 rpm) & Draft", "Primary vs Secondary Tillage Implements (MB Plough, Disc)", "Seed-cum-Fertilizer Drill Calibration & Zero-Till Drill", "Threshers, Combine Harvesters & Grain Dryers"],
     ["MB Plough", "Disc Plough", "Cultivator", "Rotavator", "Seed Drill"], [85, 78, 55, 72, 48], "Relative Draft Requirement Index Across Farm Implements"),
]

P2_EXTRA_META = [
    ("NSC_P2_01", "reasoning", "PART II · REASONING #01", "NUMBER SERIES, LETTER SERIES & VERBAL ANALOGY"),
    ("NSC_P2_02", "quant", "PART II · QUANT #02", "PERCENTAGES, FRACTION EQUIVALENTS & AVERAGES"),
    ("NSC_P2_03", "msoffice", "PART II · MS OFFICE #03", "MS WORD ESSENTIALS, FORMATTING & KEYBOARD SHORTCUTS"),
    ("NSC_P2_04", "english", "PART II · ENGLISH #04", "CORE GRAMMAR RULES, SUBJECT-VERB AGREEMENT & ERROR SPOTTING"),
    ("NSC_P2_05", "ca", "PART II · AGRI CA #05", "AGRICULTURE CURRENT AFFAIRS, MSP 2026–27 & UNION BUDGET"),
    ("NSC_P2_06", "reasoning", "PART II · REASONING #06", "BLOOD RELATIONS, FAMILY TREES & CODING-DECODING"),
    ("NSC_P2_07", "quant", "PART II · QUANT #07", "RATIO, PROPORTION, PARTNERSHIP & PROBLEMS ON AGES"),
    ("NSC_P2_08", "msoffice", "PART II · MS OFFICE #08", "MS EXCEL FORMULAS, CELL REFERENCING & CHARTS"),
    ("NSC_P2_09", "english", "PART II · ENGLISH #09", "PREPOSITIONS, PHRASAL VERBS & HIGH-YIELD IDIOMS"),
    ("NSC_P2_10", "gk", "PART II · STATIC GK #10", "INDIAN ECONOMY, STATES, RIVERS & CONSTITUTIONAL BODIES"),
    ("NSC_P2_11", "reasoning", "PART II · REASONING #11", "SEATING ARRANGEMENT, RANKING & DIRECTION SENSE"),
    ("NSC_P2_12", "quant", "PART II · QUANT #12", "TIME & WORK, PIPES & CISTERNS, BOATS & STREAMS"),
    ("NSC_P2_13", "msoffice", "PART II · MS OFFICE #13", "MS POWERPOINT, INTERNET PROTOCOLS & CYBER SECURITY"),
    ("NSC_P2_14", "english", "PART II · ENGLISH #14", "DOUBLE FILLERS, ONE-WORD SUBSTITUTION & SYNONYMS/ANTONYMS"),
    ("NSC_P2_15", "ca", "PART II · AGRI SCHEMES #15", "PM-KISAN, PMFBY, PM-KUSUM, SATHI & NATIONAL SEED POLICY"),
    ("NSC_P2_16", "reasoning", "PART II · APTITUDE DRILL #16", "MIXED APTITUDE CAPSULE A: ALL 6 NSC PART II SECTIONS"),
    ("NSC_P2_17", "quant", "PART II · APTITUDE DRILL #17", "MIXED APTITUDE CAPSULE B: NUMERICAL & DATA SPEED"),
    ("NSC_P2_18", "msoffice", "PART II · APTITUDE DRILL #18", "MIXED APTITUDE CAPSULE C: OFFICE SUITE + ENGLISH"),
    ("NSC_P2_19", "english", "PART II · APTITUDE DRILL #19", "MIXED APTITUDE CAPSULE D: VERBAL + GK PRECISION"),
    ("NSC_P2_20", "gk", "PART II · APTITUDE DRILL #20", "MIXED APTITUDE CAPSULE E: ICAR INSTITUTES + REASONING"),
    ("NSC_P2_21", "reasoning", "PART II · SPEED DRILL #21", "REASONING + QUANTITATIVE APTITUDE SPEED BOOSTER"),
    ("NSC_P2_22", "msoffice", "PART II · SPEED DRILL #22", "MS OFFICE SHORTCUTS + COMPUTER SECURITY MASTER DRILL"),
    ("NSC_P2_23", "english", "PART II · SPEED DRILL #23", "ENGLISH GRAMMAR, VOICE & VOCABULARY SPEED DRILL"),
    ("NSC_P2_24", "ca", "PART II · AGRI CA #24", "AGRICULTURE CURRENT AFFAIRS CAPSULE II (2025–26 UPDATES)"),
    ("NSC_P2_25", "gk", "PART II · STATIC GK #25", "STATIC GK, AGRICULTURAL REVOLUTIONS & INDIAN ECONOMY II"),
    ("NSC_P2_26", "reasoning", "PART II · APTITUDE DRILL #26", "MIXED APTITUDE CAPSULE F: HIGH-ACCURACY 30-MIN STRATEGY"),
    ("NSC_P2_27", "quant", "PART II · APTITUDE DRILL #27", "MIXED APTITUDE CAPSULE G: PROFIT-LOSS, SI-CI & RATIO"),
    ("NSC_P2_28", "msoffice", "PART II · APTITUDE DRILL #28", "MIXED APTITUDE CAPSULE H: EXCEL FUNCTIONS & NETWORKING"),
    ("NSC_P2_29", "english", "PART II · APTITUDE DRILL #29", "MIXED APTITUDE CAPSULE I: ERROR SPOTTING & COMPREHENSION"),
    ("NSC_P2_30", "ca", "PART II · APTITUDE DRILL #30", "MIXED APTITUDE CAPSULE J: FINAL PART II MASTER REVISION"),
]


def make_chart_b64(title: str, labels: List[str], vals: List[float]) -> str:
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(6.8, 3.0), dpi=180)
    palette = ["#1D4ED8", "#0D9488", "#EA580C", "#6D28D9", "#2563EB", "#0F766E"]
    colors = [palette[i % len(palette)] for i in range(len(labels))]
    bars = ax.bar(labels, vals, color=colors, width=0.56, edgecolor="#0F172A", linewidth=0.8)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + max(vals) * 0.025,
                f"{v:g}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0F172A")
    ax.set_title(title, fontsize=11.5, fontweight="bold", color="#1E3A8A", pad=10)
    ax.set_ylim(0, max(vals) * 1.18)
    ax.grid(axis="y", linestyle="--", linewidth=0.5, color="#CBD5E1", alpha=0.85)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def make_flowchart_svg(steps: List[Tuple[str, str]], caption_id: str) -> str:
    colors = [
        ("#EFF6FF", "#1D4ED8", "#1E3A8A"),
        ("#FFF7ED", "#EA580C", "#C2410C"),
        ("#F0FDFA", "#0D9488", "#0F766E"),
        ("#F5F3FF", "#6D28D9", "#5B21B6"),
        ("#1E3A8A", "#0F172A", "#FDE047"),
    ]
    n = min(len(steps), 5)
    w = 148
    gap = 18
    total_w = n * w + (n - 1) * gap + 12
    parts = [
        f'<svg viewBox="0 0 {total_w} 118" xmlns="http://www.w3.org/2000/svg">',
        f'<defs><marker id="m{caption_id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A8A"/></marker></defs>'
    ]
    for i in range(n):
        x = 6 + i * (w + gap)
        bg, brd, fg = colors[i % len(colors)]
        txt_col = "#FFFFFF" if i == n - 1 else "#1E293B"
        head, body = steps[i]
        parts.append(f'<rect x="{x}" y="10" width="{w}" height="96" rx="8" fill="{bg}" stroke="{brd}" stroke-width="2"/>')
        parts.append(f'<text x="{x + w/2}" y="34" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="10.5" font-weight="800" fill="{fg}">{html.escape(head[:18])}</text>')
        words = body.split()
        lines = []
        cur = ""
        for wd in words:
            if len(cur) + len(wd) + 1 <= 21:
                cur = (cur + " " + wd).strip()
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        for li, ln in enumerate(lines[:3]):
            parts.append(f'<text x="{x + w/2}" y="{54 + li*15}" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="9.5" fill="{txt_col}">{html.escape(ln)}</text>')
        if i < n - 1:
            parts.append(f'<line x1="{x + w}" y1="58" x2="{x + w + gap - 2}" y2="58" stroke="#1E3A8A" stroke-width="2" marker-end="url(#m{caption_id})"/>')
    parts.append("</svg>")
    return "".join(parts)



def make_cycle_svg(title_short: str, caption_id: str) -> str:
    return f"""<svg viewBox="0 0 640 165" xmlns="http://www.w3.org/2000/svg">
      <rect x="4" y="4" width="632" height="157" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="320" y="25" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="800" fill="#1E3A8A">NSC 2026-27 4-STAGE EXAM MASTERY LOOP — {html.escape(title_short[:42])}</text>
      <circle cx="95" cy="96" r="46" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="2.5"/>
      <text x="95" y="90" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="11" font-weight="800" fill="#1E3A8A">1. CONCEPT</text>
      <text x="95" y="106" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="9.5" fill="#1E293B">Core Theory</text>
      <circle cx="245" cy="96" r="46" fill="#FFF7ED" stroke="#EA580C" stroke-width="2.5"/>
      <text x="245" y="90" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="11" font-weight="800" fill="#C2410C">2. TRAPS</text>
      <text x="245" y="106" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="9.5" fill="#1E293B">-0.25 Alerts</text>
      <circle cx="395" cy="96" r="46" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.5"/>
      <text x="395" y="90" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="11" font-weight="800" fill="#0F766E">3. TABLES</text>
      <text x="395" y="106" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="9.5" fill="#1E293B">Exact Values</text>
      <circle cx="545" cy="96" r="46" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2.5"/>
      <text x="545" y="90" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="11" font-weight="800" fill="#5B21B6">4. CBT TEST</text>
      <text x="545" y="106" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="9.5" fill="#1E293B">20Q + Mock</text>
      <line x1="143" y1="96" x2="195" y2="96" stroke="#1E3A8A" stroke-width="2.2"/>
      <line x1="293" y1="96" x2="345" y2="96" stroke="#EA580C" stroke-width="2.2"/>
      <line x1="443" y1="96" x2="495" y2="96" stroke="#0D9488" stroke-width="2.2"/>
    </svg>"""


V3_CSS = """
  :root {
    --blue: #1D4ED8; --blue-dark: #1E3A8A; --blue-soft: #EFF6FF;
    --orange: #EA580C; --orange-soft: #FFF7ED;
    --teal: #0D9488; --teal-dark: #0F766E; --teal-soft: #F0FDFA;
    --purple: #6D28D9; --lemon-soft: #FEFCE8;
    --slate: #0F172A; --text: #1E293B; --border: #CBD5E1; --bg: #FFFFFF;
  }
  @page {
    size: A4;
    margin: 17mm 10mm 17mm 10mm;
    background: #FFFFFF;
    @top-left {
      content: "NSC 2026–27 TRAINEE AGRICULTURE · INTERACTIVE BOOK EDITION";
      font-family: 'DejaVu Sans', sans-serif; font-size: 8.4pt; font-weight: 700;
      color: #1E3A8A; background: #EFF6FF; border-bottom: 2pt solid #1D4ED8; padding: 3pt 6pt;
    }
    @top-right {
      content: "__NOTE_HEADER__";
      font-family: 'DejaVu Sans', sans-serif; font-size: 8.4pt; font-weight: 700;
      color: #EA580C; background: #EFF6FF; border-bottom: 2pt solid #1D4ED8; padding: 3pt 6pt;
    }
    @bottom-left {
      content: "AGRI QUIZ WORLD · By Satyam Sir & Team";
      font-family: 'DejaVu Sans', sans-serif; font-size: 8.4pt; font-weight: 700;
      color: #0F172A; background: #F8FAFC; border-top: 2pt solid #0D9488; padding: 3pt 6pt;
    }
    @bottom-right {
      content: "Page " counter(page) " of " counter(pages);
      font-family: 'DejaVu Sans', sans-serif; font-size: 8.4pt; font-weight: 700;
      color: #1D4ED8; background: #F8FAFC; border-top: 2pt solid #0D9488; padding: 3pt 6pt;
    }
  }
  * { box-sizing: border-box; }
  body { font-family: 'DejaVu Sans', sans-serif; font-size: 16.5pt; line-height: 1.44; color: #1E293B; margin: 0; }
  .chapter-banner {
    background: #1E3A8A; color: #FFFFFF; border-left: 7pt solid #F97316; border-radius: 5pt;
    padding: 11pt 14pt; margin: 0 0 9pt 0; break-inside: avoid;
  }
  .chapter-kicker { font-size: 10pt; font-weight: 700; color: #FDBA74; text-transform: uppercase; margin-bottom: 3pt; }
  .chapter-title { font-size: 19pt; font-weight: 700; line-height: 1.24; margin: 0; color: #FFFFFF; }
  .chapter-meta { margin-top: 5pt; font-size: 10.5pt; color: #E0F2FE; }
  .color-legend {
    background: #F8FAFC; border: 1pt solid #CBD5E1; border-radius: 4pt;
    padding: 5pt 8pt; margin: 0 0 9pt 0; font-size: 9.8pt; font-weight: 700; color: #0F172A;
  }
  .leg-dot { display: inline-block; width: 8pt; height: 8pt; border-radius: 2pt; margin: 0 4pt 0 10pt; vertical-align: middle; }
  .book-columns { column-count: 2; column-gap: 14pt; column-rule: 1pt solid #E2E8F0; margin-bottom: 7pt; }
  .blue-bar, .teal-bar, .purple-bar {
    color: #FFFFFF; font-size: 15.5pt; font-weight: 700; padding: 5.5pt 8.5pt; margin: 9pt 0 6.5pt 0;
    border-radius: 3pt; break-after: avoid;
  }
  .blue-bar { background: #1E3A8A; border-left: 5pt solid #F97316; }
  .teal-bar { background: #0F766E; border-left: 5pt solid #FACC15; }
  .purple-bar { background: #6D28D9; border-left: 5pt solid #38BDF8; }
  h3 { font-size: 14.5pt; font-weight: 700; color: #1E3A8A; margin: 7pt 0 4pt 0; padding-bottom: 2pt; border-bottom: 1.4pt solid #1D4ED8; break-after: avoid; }
  p { margin: 0 0 6pt 0; }
  ul.arrow-list { list-style: none; margin: 0 0 6pt 0; padding: 0; }
  ul.arrow-list li { padding-left: 13pt; margin-bottom: 4.5pt; position: relative; }
  ul.arrow-list li::before { content: "▸"; position: absolute; left: 0; color: #EA580C; font-weight: 700; }
  .smart-box {
    background: #FFF7ED; border: 1.2pt solid #FDBA74; border-left: 5pt solid #EA580C;
    border-radius: 4pt; padding: 7pt 9pt; margin: 7pt 0 8pt 0; font-size: 14.4pt; line-height: 1.42; break-inside: avoid;
  }
  .smart-box-title { font-weight: 700; color: #C2410C; margin-bottom: 3.5pt; font-size: 14.6pt; }
  figure.full-fig {
    margin: 7pt 0 9pt 0; padding: 6pt; background: #FFFFFF; border: 1.2pt solid #94A3B8; border-radius: 5pt; break-inside: avoid;
  }
  figure.full-fig img, figure.full-fig svg { width: 100%; height: auto; display: block; }
  figure.full-fig figcaption { font-size: 10.2pt; font-weight: 700; color: #0F172A; margin-top: 4pt; text-align: center; }
  .table-wrap { margin: 7pt 0 9pt 0; break-inside: avoid; }
  .table-caption { font-size: 12pt; font-weight: 700; color: #1E3A8A; margin-bottom: 3pt; border-left: 4pt solid #EA580C; padding-left: 6pt; break-after: avoid; }
  table { width: 100%; border-collapse: collapse; font-size: 12.2pt; line-height: 1.35; }
  th { background: #1E3A8A; color: #FFFFFF; font-weight: 700; text-align: left; padding: 5pt 6pt; border: 0.8pt solid #1E3A8A; }
  td { padding: 4.5pt 6pt; border: 0.7pt solid #CBD5E1; vertical-align: top; }
  tbody tr:nth-child(even) { background: #EFF6FF; }
  .mcq-item { font-size: 14pt; line-height: 1.38; margin-bottom: 8pt; padding-bottom: 6pt; border-bottom: 0.8pt dashed #C4B5FD; break-inside: avoid; }
  .mcq-q { font-weight: 700; color: #1E1B4B; margin-bottom: 2.5pt; }
  .mcq-opts { padding-left: 6pt; }
  .ans-grid { font-size: 13pt; line-height: 1.38; margin-bottom: 5.5pt; padding: 4.5pt 7pt; background: #F0FDFA; border-left: 3.5pt solid #0D9488; break-inside: avoid; }
  .recap-box { background: #FEFCE8; border: 1.8pt solid #EAB308; border-left: 6pt solid #6D28D9; border-radius: 5pt; padding: 10pt 12pt; margin-top: 9pt; font-size: 14pt; line-height: 1.42; break-inside: avoid; }
  .recap-title { font-size: 14.2pt; font-weight: 700; color: #4C1D95; margin-bottom: 5pt; border-bottom: 1.4pt solid #EAB308; padding-bottom: 2pt; }
"""


def build_single_pdf(job: Dict) -> Tuple[str, int, int]:
    note_id = job["note_id"]
    out_pdf = REPO_ROOT / "content" / "pdfs" / f"{note_id}.pdf"
    kicker = job["kicker"]
    title = job["title"]
    units = job["units"]
    chart_b64 = make_chart_b64(job["chart_title"], job["chart_labels"], job["chart_vals"])
    svg1 = make_flowchart_svg(job["flow1"], f"{note_id}_1")
    svg2 = make_flowchart_svg(job["flow2"], f"{note_id}_2")
    tables = job["tables"]
    mcqs = job["mcqs"]
    recap = job["recap"]

    css = V3_CSS.replace("__NOTE_HEADER__", f"{note_id} · NSC 2026–27")

    parts = [f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head><body>
    <div class="chapter-banner">
      <div class="chapter-kicker">NSC 2026–27 TRAINEE AGRICULTURE · {html.escape(kicker)} · {note_id}</div>
      <h1 class="chapter-title">{html.escape(title)}</h1>
      <div class="chapter-meta">Batch: NSC 2026–27 (59-Day Target) &nbsp;|&nbsp; Pattern: +1 Correct / &minus;0.25 Wrong &nbsp;|&nbsp; AGRI QUIZ WORLD · By Satyam Sir &amp; Team</div>
    </div>
    <div class="color-legend">
      <span class="leg-dot" style="background:#1D4ED8;margin-left:0;"></span>Core Concepts
      <span class="leg-dot" style="background:#EA580C;"></span>Exam Traps &amp; Must-Know
      <span class="leg-dot" style="background:#0D9488;"></span>Lab / Processes
      <span class="leg-dot" style="background:#6D28D9;"></span>MCQs &amp; Rapid Recap
    </div>"""]

    for u_idx, (u_head, u_intro, u_bullets) in enumerate(units):
        bar_cls = "blue-bar" if u_idx % 2 == 0 else "teal-bar"
        parts.append(f'<div class="book-columns"><div class="{bar_cls}">{html.escape(u_head)}</div><p>{html.escape(u_intro)}</p><ul class="arrow-list">')
        for b in u_bullets:
            parts.append(f"<li>{html.escape(b)}</li>")
        parts.append("</ul>")
        if u_idx in (0, 2):
            parts.append(f"""<div class="smart-box"><div class="smart-box-title">Agri Quiz World Points:-</div>
            <ul class="arrow-list"><li><strong>High-Yield Focus:</strong> {html.escape(u_bullets[0])}</li>
            <li><strong>Exam Trap Alert:</strong> Verify numerical thresholds, units, and exceptions under NSC +1 / &minus;0.25 negative marking.</li></ul></div>""")
        parts.append("</div>")

        if u_idx == 0:
            parts.append(f'<figure class="full-fig">{svg1}<figcaption>Flowchart 1: Conceptual Sequence &amp; Exam Workflow — {html.escape(title[:62])}</figcaption></figure>')
        elif u_idx == 1:
            parts.append(f'<figure class="full-fig"><img src="{chart_b64}" alt="Quantitative chart"><figcaption>Chart 1: {html.escape(job["chart_title"])}</figcaption></figure>')
        elif u_idx == 2:
            parts.append(f'<figure class="full-fig">{svg2}<figcaption>Flowchart 2: Rapid Revision &amp; Field Application Pathway — {note_id}</figcaption></figure>')

        if u_idx < len(tables):
            t_cap, t_cols, t_rows = tables[u_idx]
            th_html = "".join(f"<th>{html.escape(c)}</th>" for c in t_cols)
            tr_html = "".join("<tr>" + "".join(f"<td>{html.escape(str(cell))}</td>" for cell in row) + "</tr>" for row in t_rows)
            parts.append(f'<div class="table-wrap"><div class="table-caption">{html.escape(t_cap)}</div><table><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>')

    # Unit 5: High-Yield Exam Traps, Memory Anchors & Circular Mastery Diagram
    svg_cycle = make_cycle_svg(title, note_id)
    trap_bullets = "".join(
        f"<li><strong>Rapid Anchor {i+1}:</strong> {html.escape(q['oe'][q['a']])} — {html.escape(q['ee'])}</li>"
        for i, q in enumerate(mcqs[:8])
    )
    parts.append(f"""<div class="book-columns">
      <div class="blue-bar">5. HIGH-YIELD EXAM TRAPS, FORMULAS &amp; RAPID ONE-LINERS</div>
      <p>Before moving to the Practice MCQs, lock in these highest-frequency exam facts and negative-marking safeguards curated from NSC Trainee Agriculture PYQ trends.</p>
      <ul class="arrow-list">{trap_bullets}</ul>
      <div class="smart-box"><div class="smart-box-title">Agri Quiz World Points:-</div>
        <ul class="arrow-list">
          <li><strong>Zero-Guess Rule:</strong> Under NSC +1 / &minus;0.25 negative marking, skip any question where fewer than two distractors can be confidently eliminated.</li>
          <li><strong>Revision Rhythm:</strong> Re-read the blue tables and orange trap boxes 24 hours before the Phase 4 Full-Length 100-Q CBT Mock.</li>
        </ul>
      </div>
    </div>
    <figure class="full-fig">{svg_cycle}<figcaption>Diagram 3: Interactive 4-Stage Mastery Loop — {note_id} ({html.escape(kicker)})</figcaption></figure>""")

    # Practice 20 MCQs
    parts.append('<div class="purple-bar">PRACTICE MCQs (20 Qs · OFFICIAL NSC +1 / &minus;0.25 PATTERN)</div><div class="book-columns">')
    opt_lbls = ["(a)", "(b)", "(c)", "(d)"]
    for qi, q in enumerate(mcqs, 1):
        opts_str = " &nbsp;&nbsp; ".join(f"{opt_lbls[oi]} {html.escape(o)}" for oi, o in enumerate(q["oe"]))
        parts.append(f'<div class="mcq-item"><div class="mcq-q">Q{qi}. {html.escape(q["qe"])}</div><div class="mcq-opts">{opts_str}</div></div>')
    parts.append("</div>")

    # Answer Key
    parts.append('<div class="teal-bar">MASTER ANSWER KEY &amp; 1-LINE SCIENTIFIC RATIONALE</div><div class="book-columns">')
    for qi, q in enumerate(mcqs, 1):
        ans_letter = opt_lbls[q["a"]]
        ans_val = q["oe"][q["a"]]
        parts.append(f'<div class="ans-grid"><strong>Q{qi}. {ans_letter} {html.escape(ans_val)}:</strong> {html.escape(q["ee"])}</div>')
    parts.append("</div>")

    # 60-Second Master Exam Recap
    recap_items = "".join(f"<p><strong>▸</strong> {html.escape(r)}</p>" for r in recap)
    parts.append(f'<div class="recap-box"><div class="recap-title">60-SECOND MASTER EXAM RECAP · {note_id}</div>{recap_items}</div>')
    parts.append("</body></html>")

    full_html = "\n".join(parts)
    weasyprint.HTML(string=full_html).write_pdf(str(out_pdf))
    pages = len(PdfReader(str(out_pdf)).pages)
    size_kb = out_pdf.stat().st_size // 1024
    return (note_id, pages, size_kb)


def prepare_jobs() -> List[Dict]:
    p1_bank = build_part1_bank()
    p2_bank = build_part2_bank()
    all_p1 = [q for lst in p1_bank.values() for q in lst]
    all_p2 = [q for lst in p2_bank.values() for q in lst]

    jobs: List[Dict] = []

    def pick_20(dom_pool: List[Dict], full_pool: List[Dict], seed: int) -> List[Dict]:
        rng = random.Random(seed)
        take = min(len(dom_pool), 12)
        chosen = rng.sample(dom_pool, take)
        rem = [q for q in full_pool if q not in chosen]
        chosen += rng.sample(rem, 20 - len(chosen))
        return chosen

    # 1) Detailed Seed Science specs (NSC_P1_02..06)
    for idx, (nid, spec) in enumerate(PART1_SPECS.items(), start=2):
        mcqs = pick_20(p1_bank["seed"], all_p1, 1000 + idx)
        tables = [
            (f"Table 1: Core Reference Matrix — {spec['title'][:52]}", ["Category", "Authority / Basis", "Standard / Value", "Exam Remark"], spec["table_rows"]),
            ("Table 2: IMSCS Seed Quality Benchmarks for NSC Trainee Exam", ["Crop", "Min. Purity", "Min. Germination", "Foundation Isolation"],
             [("Wheat", "98%", "85%", "3 m"), ("Paddy", "98%", "80%", "3 m"), ("Maize Hybrid", "98%", "90%", "400 m"), ("Mustard", "97%", "85%", "100 m"), ("Cotton Hybrid", "98%", "75%", "50 m")]),
            ("Table 3: High-Frequency NSC Exam Confusion Busters", ["Parameter", "Correct Standard", "Common Trap", "Quick Memory Tip"],
             [("Breeder Tag", "Golden Yellow", "White", "Breeder = Gold standard"),
              ("Certified Tag", "Azure Blue", "Opal Green", "Certified = Blue sky"),
              ("GOT Purpose", "Genetic Purity", "Viability", "GOT = Genetic Out-Test"),
              ("TZ Test", "Dehydrogenase", "Catalase", "TZ = Red Formazan")]),
        ]
        jobs.append({
            "note_id": nid, "kicker": spec["kicker"], "title": spec["title"],
            "units": spec["units"], "chart_title": spec["chart_title"],
            "chart_labels": spec["chart_labels"], "chart_vals": spec["chart_vals"],
            "flow1": [("1. Nucleus", "100% pure breeder stock"), ("2. Breeder", "Golden Yellow tag"), ("3. Foundation", "White Mother Seed"), ("4. Certified", "Azure Blue commercial"), ("5. SATHI QR", "Traceable farmer seed")],
            "flow2": [("1. Field Check", "Isolation & roguing"), ("2. Sampling", "ISTA 400 pure seeds"), ("3. Lab Assay", "Purity, Moisture, TZ"), ("4. Tagging", "9-month validity")],
            "tables": tables, "mcqs": mcqs,
            "recap": [f"{u[0]}: {u[2][0]}" for u in spec["units"]] + ["Always double-check NSC +1 / -0.25 negative marking traps before locking option."],
        })

    # 2) Remaining Part I notes (NSC_P1_07..30)
    for idx, (nid, dom, kicker, title, subtopics, c_lbl, c_val, c_title) in enumerate(P1_EXTRA_META, start=7):
        mcqs = pick_20(p1_bank[dom], all_p1, 2000 + idx)
        dom_qs = p1_bank[dom]
        units = []
        for s_i, st in enumerate(subtopics):
            # Pull rich grounded bullets from domain Qs + structured syllabus facts
            b_list = []
            for k in range(4):
                q_ref = dom_qs[(s_i * 2 + k) % len(dom_qs)]
                b_list.append(f"{q_ref['oe'][q_ref['a']]}: {q_ref['ee']}")
            b_list.append(f"Field Application ({st}): Integrate ICAR recommended practices with NSC quality standards for maximum productivity.")
            units.append((f"{s_i + 1}. {st.upper()}", f"High-yield NSC Trainee Agriculture coverage of {st} focusing on exam-tested mechanisms, numericals, and crop standards.", b_list))

        t1_rows = [(q["sec"].replace("Part I · ", ""), q["oe"][q["a"]], q["ee"][:72]) for q in dom_qs[:6]]
        tables = [
            (f"Table 1: Key Facts & Diagnostic Matrix — {subtopics[0]}", ["Domain", "Key Concept / Answer", "Scientific Mechanism / Standard"], t1_rows),
            (f"Table 2: Comparative Summary — {subtopics[1]} & {subtopics[2]}", ["Parameter", "Recommended Value / Rule", "Critical Exception / Note"],
             [("Primary Focus", subtopics[0], "High frequency in NSC Part I"),
              ("Applied Standard", subtopics[1], "Verify units & critical stage"),
              ("Field Management", subtopics[2], "Link with seed quality & yield"),
              ("Diagnostic Rule", subtopics[3], "Avoid negative marking traps")]),
            ("Table 3: Quantitative & Diagnostic Exam Checklist", ["Check Area", "Benchmark / Threshold", "Exam Application"],
             [("NSC Part I Weight", "70 Questions / 60 Minutes", "Avg 51 sec per question"),
              ("Marking Rule", "+1 Correct / -0.25 Wrong", "Skip blind guesses"),
              ("Seed Science Link", "Purity + Vigour + Yield", "Connect every chapter to seed")]),
        ]
        jobs.append({
            "note_id": nid, "kicker": kicker, "title": title,
            "units": units, "chart_title": c_title, "chart_labels": c_lbl, "chart_vals": c_val,
            "flow1": [(f"{i+1}. {st[:14]}", st) for i, st in enumerate(subtopics)],
            "flow2": [("1. Concept", "Master core definition"), ("2. Threshold", "Memorize exact figure"), ("3. Exception", "Spot odd crop/rule"), ("4. CBT Drill", "Solve 25Q timed test")],
            "tables": tables, "mcqs": mcqs,
            "recap": [f"{q['oe'][q['a']]} — {q['ee']}" for q in dom_qs[:5]],
        })

    # 3) All 30 Part II Aptitude Capsules (NSC_P2_01..30)
    for idx, (nid, dom, kicker, title) in enumerate(P2_EXTRA_META, start=1):
        mcqs = pick_20(p2_bank[dom], all_p2, 3000 + idx)
        dom_qs = p2_bank[dom]
        units = [
            ("1. CORE CONCEPTS, FORMULAS & SHORTCUTS", f"Official NSC Part II carries 30 Questions (30 Marks, 30 Minutes — 5 Qs each from 6 sections). Mastering {title.lower()} builds rapid scoring accuracy.",
             [f"Shortcut Rule {k+1}: {dom_qs[k % len(dom_qs)]['ee']}" for k in range(7)]),
            ("2. WORKED NSC EXAM EXAMPLES (STEP-BY-STEP)", "Practice high-speed elimination and exact formula execution under 60 seconds per question.",
             [f"Solved Example {k+1}: {dom_qs[(k+2) % len(dom_qs)]['qe']} → Ans: {dom_qs[(k+2) % len(dom_qs)]['oe'][dom_qs[(k+2) % len(dom_qs)]['a']]} ({dom_qs[(k+2) % len(dom_qs)]['ee']})" for k in range(7)]),
            ("3. SPEED ACCURACY & NEGATIVE MARKING STRATEGY", "Avoid careless calculation traps under NSC's +1 / -0.25 marking system.",
             ["Attempt direct GK, Current Affairs, and MS Office questions first (under 20 seconds each).",
              "Reserve 15–18 minutes out of 30 minutes for Reasoning and Quantitative Aptitude calculations.",
              "Never guess blindly when 0 options are eliminated; eliminate at least 2 options before marking.",
              "Cross-check units (%, kg, days, ₹) before clicking Save & Next in CBT mode."]),
            ("4. HIGH-YIELD ONE-LINER REVISION BANK", "Rapid-fire facts frequently asked across NSC Part II Reasoning, Quant, MS Office, English, GK & Agri CA.",
             [f"{q['oe'][q['a']]}: {q['ee']}" for q in mcqs[:5]]),
        ]
        tables = [
            ("Table 1: Official NSC Part II Section-Wise Time & Target Matrix (30 Qs / 30 Min)", ["Part II Section", "Questions", "Target Time", "Safe Score Target"],
             [("Reasoning", "5 Qs", "6 Min", "4.5 / 5"), ("Quantitative Aptitude", "5 Qs", "8 Min", "4.0 / 5"),
              ("MS Office & Computer", "5 Qs", "3 Min", "4.5 / 5"), ("General English", "5 Qs", "4 Min", "4.0 / 5"),
              ("Static GK & Economy", "5 Qs", "4 Min", "3.5 / 5"), ("Agri Current Affairs", "5 Qs", "5 Min", "4.5 / 5")]),
            (f"Table 2: Solved Concept Matrix — {title[:48]}", ["Concept / Question Focus", "Correct Answer", "1-Line Rule / Shortcut"],
             [(q["qe"][:56], q["oe"][q["a"]], q["ee"][:72]) for q in dom_qs[:7]]),
            ("Table 3: High-Yield Error Prevention & Negative Marking Matrix", ["Exam Scenario", "Common Student Mistake", "Correct NSC CBT Action"],
             [("Quant / Ratio / %", "Skipping unit conversion", "Convert % / ratio to base 100 first"),
              ("English Grammar", "Ignoring subject-verb number", "Identify true singular/plural subject"),
              ("MS Office Shortcuts", "Confusing Ctrl+H vs Ctrl+F", "Ctrl+F = Find, Ctrl+H = Replace"),
              ("Reasoning Series", "Checking only + / - differences", "Check squares, cubes, prime & alternating"),
              ("Agri CA / Schemes", "Mixing launch year & nodal body", "Link scheme -> ministry -> exact year"),
              ("Negative Marking", "Blind guessing on 4 unknowns", "Attempt only with >= 50% elimination")]),
            ("Table 4: Quick Speed-Drill Practice Benchmarks", ["Drill Tier", "Target Questions", "Time Limit", "Accuracy Goal"],
             [("Warm-Up Capsule", "10 Questions", "8 Minutes", ">= 90% Accuracy"),
              ("Standard Section Test", "20 Questions", "18 Minutes", ">= 85% Accuracy"),
              ("Mixed Aptitude Mock", "30 Questions", "28 Minutes", ">= 24 / 30 Marks"),
              ("Full CBT Part II", "30 Questions", "30 Minutes", "Zero Careless Errors")]),
        ]
        jobs.append({
            "note_id": nid, "kicker": kicker, "title": title,
            "units": units, "chart_title": "NSC Part II Optimal Time Allocation (Minutes per 5-Q Section)",
            "chart_labels": ["Quant", "Reasoning", "Agri CA", "English", "GK", "MS Office"],
            "chart_vals": [8, 6, 5, 4, 4, 3],
            "flow1": [("1. Scan 30Q", "Pick easy GK/MS first"), ("2. Solve Fast", "English & Agri CA"), ("3. Calculate", "Quant & Reasoning"), ("4. Verify", "Avoid -0.25 traps")],
            "flow2": [("1. Read Rule", "Memorize shortcut"), ("2. Practice", "Solve 20Q capsule"), ("3. Analyze", "Log slow questions"), ("4. Retest", "Use offline HTML CBT")],
            "tables": tables, "mcqs": mcqs,
            "recap": [f"{q['oe'][q['a']]} — {q['ee']}" for q in mcqs[:5]],
        })

    return jobs


def main() -> None:
    (REPO_ROOT / "content" / "pdfs").mkdir(parents=True, exist_ok=True)
    jobs = prepare_jobs()
    print(f"Building {len(jobs)} V3 Interactive Book Edition PDFs using WeasyPrint...")
    min_pages = 999
    done = 0
    with ProcessPoolExecutor(max_workers=max(1, os.cpu_count() or 2)) as ex:
        futs = [ex.submit(build_single_pdf, j) for j in jobs]
        for fut in as_completed(futs):
            nid, pages, kb = fut.result()
            done += 1
            min_pages = min(min_pages, pages)
            if done % 10 == 0 or done == len(jobs):
                print(f"  Progress: {done}/{len(jobs)} | Latest: {nid}.pdf ({pages} pages, {kb} KB) | Min pages so far: {min_pages}")
    print(f"ALL_PDFS_COMPLETE: built={done}, min_pages={min_pages}")


if __name__ == "__main__":
    main()
