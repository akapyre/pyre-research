# Compound library content for pyreresearch.com/compounds/
#
# Each compound becomes compounds/<slug>.html. Cite a paper inline with
# [[PMID]] (it must be in refs.json) or [[key]] for an entry in WEB_REFS.
# The builder numbers citations in the order they first appear.
#
# Keep every page educational: what it is, how it works, what studies show.
# No vendors, sourcing, purchase links, codes, or dosing instructions.

SKOOL_CLASSROOM = "https://www.skool.com/peptides-101-9175/classroom"
SKOOL_JOIN = "https://www.skool.com/peptides-101-9175/about?ref=94d158cb9b9c4572948aa9f240f013f4"

# Category -> the Peptides 101 Classroom course that goes deeper on it.
# "url" is a placeholder (the Classroom home) until the exact course or
# lesson link is filled in.
CATEGORIES = {
    "healing": {"icon": "bandage", "glow": "#fb7185", "label": "Healing & recovery", "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM},
    "glp": {"icon": "scale", "glow": "#2dd4bf", "label": "GLP-1 & metabolic", "course": "The Ultimate GLP Course", "url": SKOOL_CLASSROOM},
    "gh": {"icon": "trending-up", "glow": "#fbbf24", "label": "Growth hormone axis", "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM},
    "energy": {"icon": "zap", "glow": "#facc15", "label": "Mitochondria & energy", "course": "The Full Energy Course", "url": SKOOL_CLASSROOM},
    "nootropic": {"icon": "brain", "glow": "#a78bfa", "label": "Nootropics & mood", "course": "Nootropics 101", "url": SKOOL_CLASSROOM},
    "bioregulator": {"icon": "dna", "glow": "#60a5fa", "label": "Bioregulators & longevity", "course": "Bioregulators 101", "url": SKOOL_CLASSROOM},
    "fatloss": {"icon": "flame", "glow": "#fb923c", "label": "Fat loss", "course": "Fat Loss", "url": SKOOL_CLASSROOM},
    "hormone": {"icon": "heart", "glow": "#f472b6", "label": "Sexual health & hormones", "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM},
    "immune": {"icon": "shield", "glow": "#38bdf8", "label": "Immune & antimicrobial", "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM},
    "skin": {"icon": "sun", "glow": "#fcd34d", "label": "Skin & pigment", "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM},
    "gut": {"icon": "sprout", "glow": "#4ade80", "label": "Gut & inflammation", "course": "Gut Health", "url": SKOOL_CLASSROOM},
}

# Evidence levels, strongest first.
EVIDENCE = {
    "approved": {"label": "Approved drug", "tone": "strong",
                 "desc": "Approved by the FDA for at least one medical use."},
    "trials": {"label": "Human trials", "tone": "good",
               "desc": "Tested in randomized human trials, but not approved for any use."},
    "limited": {"label": "Limited human data", "tone": "mid",
                "desc": "Mostly animal and lab work, with only small or uncontrolled human studies."},
    "preclinical": {"label": "Animal & lab only", "tone": "low",
                    "desc": "No published human trials. Results come from cells and animals."},
}

WEB_REFS = {
    "fda-forzinity": {
        "title": "FDA grants accelerated approval to first treatment for Barth syndrome",
        "source": "U.S. Food and Drug Administration press release", "year": "2025",
        "url": "https://www.fda.gov/news-events/press-announcements/fda-grants-accelerated-approval-first-treatment-barth-syndrome",
    },
    "fda-bulks": {
        "title": "Certain bulk drug substances for use in compounding that may present significant safety risks",
        "source": "U.S. Food and Drug Administration", "year": "2026",
        "url": "https://www.fda.gov/drugs/human-drug-compounding/certain-bulk-drug-substances-use-compounding-may-present-significant-safety-risks",
    },
}

COMPOUNDS = [
    # ---------------------------------------------------------------- healing
    {
        "slug": "bpc-157", "sequence": "G E P P P G K P A D D A G L V", "name": "BPC-157", "aka": ["Body Protection Compound 157", "PL 14736"],
        "category": "healing", "evidence": "limited",
        "kind": "Synthetic peptide, 15 amino acids",
        "status": "Not approved for any human use",
        "tagline": "A gastric-derived peptide with a large animal literature on tendon, ligament and gut healing, and almost no controlled human data.",
        "overview": [
            "BPC-157 is a 15-amino-acid peptide based on a sequence found in a protein in human gastric juice. Most of what is known about it comes from one research group in Zagreb and a long series of rat studies on tendon, ligament, muscle and gut injury [[30915550]].",
            "Recent systematic and narrative reviews agree on the same picture: consistent positive results in animals, very little human evidence, and no clinical safety data [[40756949]] [[40789979]].",
        ],
        "mechanism": [
            "Reviews describe activity on several overlapping repair pathways rather than one receptor. The most cited is increased VEGFR2 signaling and nitric oxide production through the Akt-eNOS axis, which supports new blood vessel growth in poorly supplied tissue like tendon [[40789979]].",
            "It is also reported to activate ERK1/2 signaling and fibroblast activity, and to have anti-inflammatory effects in animal injury models [[40789979]].",
        ],
        "findings": [
            "Animal models of tendon, ligament and muscle injury show faster and more complete healing with BPC-157 [[30915550]].",
            "A 2025 systematic review of orthopaedic sports medicine use found only level IV and V evidence (case series and expert opinion) in humans [[40756949]].",
            "The largest human report is a retrospective series of 16 patients with knee pain, where 14 reported relief. It had no control group [[34324435]].",
        ],
        "safety": [
            "No clinical safety data in humans have been published [[40756949]].",
            "Reviewers flag risks from unregulated manufacturing and contamination, and note it is banned in tested sport [[40756949]].",
            "Because it promotes blood vessel growth, some reviewers raise a theoretical concern about use alongside existing tumors. This has not been studied [[40789979]].",
        ],
        "related": ["tb-500", "kpv", "ghk-cu"],
    },
    {
        "slug": "tb-500", "sequence": "L K K T E T Q", "name": "TB-500", "aka": ["Thymosin beta-4 fragment", "LKKTETQ"],
        "category": "healing", "evidence": "preclinical",
        "kind": "Synthetic fragment of thymosin beta-4",
        "status": "Not approved for any human use",
        "tagline": "A short fragment of thymosin beta-4, a natural actin-binding protein studied for wound and eye healing.",
        "overview": [
            "Thymosin beta-4 (Tβ4) is a 43-amino-acid protein found in almost every cell, especially platelets. It binds actin, the protein that lets cells move and change shape [[17468232]].",
            "TB-500 is the name used for a short synthetic piece of Tβ4 (the LKKTETQ sequence) [[fda-bulks]]. Almost all published research is on the full Tβ4 protein, not this fragment, so results should not be assumed to carry over.",
        ],
        "mechanism": [
            "Tβ4 sequesters actin and helps cells migrate into a wound. It is also reported to promote new blood vessel growth, reduce inflammation and reduce cell death [[19668473]] [[35462518]].",
            "Researchers note that the exact mechanisms behind its effects outside the cell are still poorly understood [[17468232]].",
        ],
        "findings": [
            "In corneal injury models, Tβ4 sped up wound closure and reduced inflammation [[19668473]].",
            "Full-length Tβ4 eye drops progressed into human clinical testing for dry eye and other ocular surface disorders [[30063853]].",
            "Reviews of skin wounds, burns and ulcers report benefits in animals and early clinical work with the full protein [[35462518]].",
        ],
        "safety": [
            "There are no published human safety studies on the TB-500 fragment itself.",
            "It is prohibited in tested sport.",
        ],
        "related": ["bpc-157", "ghk-cu"],
    },
    {
        "slug": "ghk-cu", "sequence": "G H K Cu", "name": "GHK-Cu", "aka": ["Copper peptide", "Glycyl-L-histidyl-L-lysine copper"],
        "category": "healing", "evidence": "limited",
        "kind": "Naturally occurring tripeptide bound to copper",
        "status": "Used in cosmetics; not approved as a drug",
        "tagline": "A copper-binding tripeptide found in human blood, best known from skin care and wound-healing research.",
        "overview": [
            "GHK is a three-amino-acid peptide (glycine, histidine, lysine) found in human plasma, saliva and urine. It binds copper strongly, and the copper complex is called GHK-Cu [[35083444]].",
            "Its levels in blood fall with age, which is part of why it is studied as an anti-aging and skin-repair molecule [[35083444]].",
        ],
        "mechanism": [
            "GHK-Cu supports tissue remodeling: it stimulates collagen and other skin matrix proteins and has antioxidant and anti-inflammatory effects in lab and animal studies [[35083444]].",
            "Gene-expression analyses suggest GHK can shift the activity of thousands of human genes, which reviewers describe as moving cells toward a healthier profile [[26236730]].",
        ],
        "findings": [
            "In cosmetic studies, products with GHK-Cu improved skin firmness, elasticity, fine lines and photodamage [[26236730]].",
            "Wound-healing benefits have been shown in rats, mice and pigs [[26236730]].",
            "Early mouse work suggests GHK may partly reverse age-related cognitive decline, but this is preliminary [[35083444]].",
            "GHK-Cu does not pass through skin easily. Microneedle pre-treatment greatly increased how much reached deeper skin layers in one study [[25690343]].",
        ],
        "safety": [
            "Topical use in cosmetics has a long track record. Injected use has not been studied in controlled human trials.",
        ],
        "related": ["bpc-157", "tb-500", "epitalon"],
    },
    {
        "slug": "kpv", "sequence": "K P V", "name": "KPV", "aka": ["Lys-Pro-Val", "alpha-MSH (11-13)"],
        "category": "gut", "evidence": "preclinical",
        "kind": "Tripeptide from the tail of alpha-MSH",
        "status": "Not approved for any human use",
        "tagline": "A three-amino-acid fragment of alpha-MSH studied for calming gut inflammation in colitis models.",
        "overview": [
            "KPV is the last three amino acids (lysine, proline, valine) of alpha-melanocyte-stimulating hormone, a natural anti-inflammatory hormone [[18061177]].",
            "Research has focused on inflammatory bowel disease, mostly in mouse and rat colitis models [[18061177]] [[28143741]].",
        ],
        "mechanism": [
            "KPV is carried into gut lining and immune cells by PepT1, a transporter that becomes more active in inflamed colon tissue [[18061177]].",
            "Inside cells it blocks NF-κB and MAP kinase inflammatory signaling, lowering inflammatory cytokines at very low concentrations [[18061177]].",
        ],
        "findings": [
            "Given in drinking water, KPV reduced the severity of chemically induced colitis in mice [[18061177]].",
            "Delivering KPV in targeted nanoparticles helped gut lining heal and reduced inflammation in a mouse colitis model [[28143741]].",
            "KPV breaks down quickly. A stabilizing hydrogel improved its effect when given rectally in rats [[34547895]].",
        ],
        "safety": [
            "No human clinical trials have been published, so human safety is unknown.",
        ],
        "related": ["bpc-157", "selank"],
    },
    # -------------------------------------------------------------------- glp
    {
        "slug": "semaglutide", "name": "Semaglutide", "aka": ["Wegovy", "Ozempic", "Rybelsus"],
        "category": "glp", "evidence": "approved",
        "kind": "GLP-1 receptor agonist",
        "status": "FDA-approved (type 2 diabetes, chronic weight management)",
        "tagline": "The once-weekly GLP-1 drug behind the modern weight-loss era, with large outcome trials behind it.",
        "overview": [
            "Semaglutide is a long-acting version of GLP-1, a gut hormone released after eating. It is approved for type 2 diabetes and for chronic weight management.",
            "In the STEP 1 trial of 1,961 adults with overweight or obesity, weekly semaglutide led to an average 14.9% weight loss over 68 weeks, compared with 2.4% on placebo [[33567185]].",
        ],
        "mechanism": [
            "It activates GLP-1 receptors in the pancreas (more insulin when glucose is high, less glucagon), the stomach (slower emptying) and the brain (less appetite and food reward).",
        ],
        "findings": [
            "STEP 1: 86% of people on semaglutide lost at least 5% of body weight, versus 32% on placebo [[33567185]].",
            "A pooled analysis of four trials found semaglutide lowered the risk of cardiovascular death or worsening heart failure in people with heart failure with preserved ejection fraction [[39222642]].",
            "A post hoc analysis of the STEP trials found no increase in depression or suicidal thoughts compared with placebo [[39226070]].",
        ],
        "safety": [
            "Nausea, vomiting, diarrhea and constipation are the most common side effects, mostly while the dose is being increased [[33567185]].",
            "Prescribing information lists warnings including pancreatitis, gallbladder disease and a boxed warning on thyroid C-cell tumors seen in rodents.",
        ],
        "related": ["tirzepatide", "cagrilintide", "retatrutide", "amycretin"],
    },
    {
        "slug": "tirzepatide", "name": "Tirzepatide", "aka": ["Zepbound", "Mounjaro"],
        "category": "glp", "evidence": "approved",
        "kind": "Dual GIP and GLP-1 receptor agonist",
        "status": "FDA-approved (type 2 diabetes, chronic weight management)",
        "tagline": "A dual GIP and GLP-1 agonist that pushed average trial weight loss past 20%.",
        "overview": [
            "Tirzepatide is a single molecule that activates two gut-hormone receptors, GIP and GLP-1. It is approved for type 2 diabetes and chronic weight management.",
            "In SURMOUNT-1, adults with obesity lost 15% to 21% of body weight over 72 weeks depending on dose, compared with 3.1% on placebo [[35658024]].",
        ],
        "mechanism": [
            "GLP-1 activity lowers appetite and slows stomach emptying. Adding GIP activity is thought to add to the effects on appetite, insulin release and fat tissue, though how much GIP contributes is still debated.",
        ],
        "findings": [
            "SURMOUNT-1 (2,539 adults): average weight change was -15.0%, -19.5% and -20.9% across the three doses studied, versus -3.1% with placebo [[35658024]].",
        ],
        "safety": [
            "Gastrointestinal side effects were the most common and mostly mild to moderate, occurring mainly during dose escalation [[35658024]].",
            "Warnings are similar to other drugs in this class, including pancreatitis, gallbladder disease and a boxed warning on thyroid C-cell tumors in rodents.",
        ],
        "related": ["semaglutide", "retatrutide", "cagrilintide"],
    },
    {
        "slug": "retatrutide", "name": "Retatrutide", "aka": ["LY3437943"],
        "category": "glp", "evidence": "trials",
        "kind": "Triple GIP, GLP-1 and glucagon receptor agonist",
        "status": "Investigational; not approved",
        "tagline": "A triple-hormone agonist that produced about 24% average weight loss at 48 weeks in its phase 2 trial.",
        "overview": [
            "Retatrutide activates three receptors: GIP, GLP-1 and glucagon. It is still in development and is not approved for any use.",
            "In its phase 2 trial of 338 adults with obesity, the highest dose produced an average 24.2% weight loss at 48 weeks, compared with 2.1% on placebo [[37366315]].",
        ],
        "mechanism": [
            "GIP and GLP-1 activity reduce appetite and improve insulin response. The added glucagon activity is thought to raise energy expenditure and increase fat burning in the liver.",
        ],
        "findings": [
            "At 48 weeks, every participant on the two highest doses lost at least 5% of body weight, and 83% on the highest dose lost at least 15% [[37366315]].",
            "Weight loss had not fully leveled off by 48 weeks at the higher doses [[37366315]].",
        ],
        "safety": [
            "Gastrointestinal side effects were the most common and related to dose. Heart rate rose in a dose-dependent way and peaked around 24 weeks [[37366315]].",
            "Larger phase 3 trials are needed to define long-term safety.",
        ],
        "related": ["tirzepatide", "semaglutide", "amycretin"],
    },
    {
        "slug": "cagrilintide", "name": "Cagrilintide", "aka": ["CagriSema (with semaglutide)"],
        "category": "glp", "evidence": "trials",
        "kind": "Long-acting amylin analogue",
        "status": "Investigational; not approved",
        "tagline": "A long-acting amylin analogue studied mainly in combination with semaglutide as CagriSema.",
        "overview": [
            "Amylin is a hormone released from the pancreas alongside insulin. It signals fullness and slows stomach emptying. Cagrilintide is a long-acting, once-weekly version of it [[33894838]].",
            "It is being developed mostly as a combination with semaglutide, called CagriSema.",
        ],
        "mechanism": [
            "Cagrilintide activates amylin and calcitonin receptors in the brain, which reduces appetite through a different pathway than GLP-1. Pairing the two is meant to add their effects together [[33894838]].",
        ],
        "findings": [
            "REDEFINE 1 (3,417 adults with overweight or obesity): cagrilintide plus semaglutide led to an average 20.4% weight loss at 68 weeks, versus 3.0% with placebo [[40544433]].",
            "REDEFINE 2 (adults with obesity and type 2 diabetes): average weight loss was 13.7% versus 3.4% with placebo [[40544432]].",
            "In REDEFINE 1, the combination produced more weight loss than either drug alone [[40544433]].",
        ],
        "safety": [
            "Gastrointestinal side effects were the most common, similar to GLP-1 drugs [[40544433]].",
        ],
        "related": ["semaglutide", "amycretin", "tirzepatide"],
    },
    {
        "slug": "amycretin", "name": "Amycretin", "aka": ["NNC0487-0111"],
        "category": "glp", "evidence": "trials",
        "kind": "Single-molecule GLP-1 and amylin receptor agonist",
        "status": "Investigational; not approved",
        "tagline": "One molecule that hits both GLP-1 and amylin receptors, with striking early weight-loss results.",
        "overview": [
            "Amycretin combines GLP-1 and amylin activity in a single molecule, rather than giving two drugs together like CagriSema [[40550231]].",
            "It has been tested as a weekly injection and as an oral tablet in early-phase trials [[40550229]] [[40550231]].",
        ],
        "mechanism": [
            "By activating both the GLP-1 and amylin receptors, it targets two separate appetite and fullness pathways at once. Rodent studies showed weight loss and improved metabolic markers [[40706446]].",
        ],
        "findings": [
            "In a phase 1b/2a trial of weekly injections, average weight change was -24.3% at 36 weeks at the highest dose studied, versus -1.1% with placebo [[40550231]].",
            "A first-in-human trial of the oral form found it safe and tolerable enough to keep studying [[40550229]].",
        ],
        "safety": [
            "Gastrointestinal side effects were frequent and rose with dose, at rates similar to early studies of GLP-1 and amylin drugs. Many participants left the injection trial early [[40550231]].",
        ],
        "related": ["cagrilintide", "semaglutide", "retatrutide"],
    },
    # --------------------------------------------------------------------- gh
    {
        "slug": "tesamorelin", "name": "Tesamorelin", "aka": ["Egrifta"],
        "category": "gh", "evidence": "approved",
        "kind": "Growth hormone-releasing hormone (GHRH) analogue",
        "status": "FDA-approved (excess abdominal fat in HIV lipodystrophy)",
        "tagline": "The only FDA-approved GHRH analogue, used to reduce visceral belly fat in people with HIV.",
        "overview": [
            "Tesamorelin is a stabilized version of GHRH, the hypothalamic hormone that tells the pituitary to release growth hormone. It is approved to reduce excess abdominal fat in people with HIV-associated lipodystrophy.",
        ],
        "mechanism": [
            "It binds GHRH receptors in the pituitary and increases the body's own pulsatile growth hormone release, which raises IGF-1. Growth hormone promotes breakdown of visceral fat.",
        ],
        "findings": [
            "Over 52 weeks, visceral fat stayed about 18% lower than baseline and triglycerides fell, while glucose measures did not change in a clinically meaningful way [[18690162]].",
            "When treatment stopped, visceral fat came back [[18690162]].",
            "In people who responded, fat density on CT scans also improved, a sign of healthier fat tissue [[33756511]].",
        ],
        "safety": [
            "It was generally well tolerated over 52 weeks in the trial extension [[18690162]].",
        ],
        "related": ["cjc-1295", "ipamorelin"],
    },
    {
        "slug": "cjc-1295", "name": "CJC-1295", "aka": ["DAC:GRF", "CJC-1295 with DAC"],
        "category": "gh", "evidence": "limited",
        "kind": "Long-acting GHRH analogue",
        "status": "Not approved for any human use",
        "tagline": "A long-acting GHRH analogue that raised growth hormone and IGF-1 for days after one injection in a small human study.",
        "overview": [
            "CJC-1295 is a modified GHRH analogue designed to bind albumin in the blood, which makes it last far longer than natural GHRH [[16352683]].",
            "The main published human data come from one randomized, placebo-controlled study in healthy adults [[16352683]].",
        ],
        "mechanism": [
            "Like tesamorelin, it activates GHRH receptors in the pituitary to increase growth hormone release, which in turn raises IGF-1. Its albumin binding gave it an estimated half-life of about 6 to 8 days [[16352683]].",
        ],
        "findings": [
            "One injection raised average growth hormone levels 2- to 10-fold for 6 days or more, and IGF-1 1.5- to 3-fold for 9 to 11 days [[16352683]].",
            "With repeated doses, IGF-1 stayed above baseline for up to 28 days [[16352683]].",
        ],
        "safety": [
            "No serious adverse reactions were reported in that study, but it was small and short [[16352683]].",
            "It is prohibited in tested sport.",
        ],
        "related": ["ipamorelin", "tesamorelin"],
    },
    {
        "slug": "ipamorelin", "sequence": "Aib H Nal dF K", "name": "Ipamorelin", "aka": ["NNC 26-0161"],
        "category": "gh", "evidence": "limited",
        "kind": "Growth hormone secretagogue (ghrelin receptor agonist)",
        "status": "Not approved for any human use",
        "tagline": "A ghrelin-receptor agonist known for releasing growth hormone without the cortisol and prolactin spikes of older secretagogues.",
        "overview": [
            "Ipamorelin is a five-amino-acid peptide developed in the 1990s. It was described as the first growth hormone secretagogue selective for growth hormone [[9849822]].",
        ],
        "mechanism": [
            "It activates the ghrelin receptor (GHS-R1a) in the pituitary and hypothalamus, triggering a pulse of growth hormone. This is a different receptor than GHRH analogues like CJC-1295 use [[9849822]].",
            "Unlike GHRP-6 and GHRP-2, it did not raise ACTH or cortisol in animal studies, even at doses more than 200 times higher than needed for growth hormone release [[9849822]].",
        ],
        "findings": [
            "In its original pharmacology work, ipamorelin showed growth hormone release potency similar to GHRP-6 with much better selectivity [[9849822]].",
        ],
        "safety": [
            "Long-term human safety data are lacking.",
            "It is prohibited in tested sport.",
        ],
        "related": ["cjc-1295", "tesamorelin"],
    },
    # ----------------------------------------------------------------- energy
    {
        "slug": "ss-31", "sequence": "dR Dmt K F", "name": "SS-31", "aka": ["Elamipretide", "Forzinity", "Bendavia"],
        "category": "energy", "evidence": "approved",
        "kind": "Mitochondria-targeted tetrapeptide",
        "status": "FDA accelerated approval (Barth syndrome, 2025)",
        "tagline": "A mitochondria-targeting peptide that became the first approved treatment for Barth syndrome.",
        "overview": [
            "SS-31, developed as elamipretide, is a small peptide that concentrates in the inner membrane of mitochondria, the energy-producing parts of cells.",
            "In September 2025 the FDA granted it accelerated approval as Forzinity, the first treatment for Barth syndrome, a rare inherited mitochondrial disease [[fda-forzinity]].",
        ],
        "mechanism": [
            "It binds to the inner part of mitochondria, where it improves mitochondrial structure and function, according to the FDA's approval announcement [[fda-forzinity]].",
        ],
        "findings": [
            "In a dose-escalation trial in primary mitochondrial myopathy, the highest dose improved 6-minute walk distance after 5 days [[29500292]].",
            "A 4-week crossover trial showed a meaningful walk-test change that did not reach statistical significance [[32096613]].",
            "The larger phase 3 MMPOWER-3 trial (218 people) did not meet its primary endpoints [[37268435]].",
            "In dry age-related macular degeneration, it missed its main endpoints but slowed loss of one retinal layer [[39605874]].",
        ],
        "safety": [
            "In MMPOWER-3 it was well tolerated, with most adverse events mild to moderate [[37268435]].",
        ],
        "related": ["mots-c", "slu-pp-332"],
    },
    {
        "slug": "mots-c", "sequence": "M R W Q E M G Y I F Y P R K L R", "name": "MOTS-c", "aka": ["Mitochondrial ORF of the 12S rRNA type-c"],
        "category": "energy", "evidence": "preclinical",
        "kind": "Mitochondrial-derived peptide, 16 amino acids",
        "status": "Not approved for any human use",
        "tagline": "A peptide encoded in mitochondrial DNA that acts like an exercise signal in mouse studies.",
        "overview": [
            "MOTS-c is a 16-amino-acid peptide encoded in mitochondrial DNA rather than in the cell nucleus. It was discovered in 2015 [[25738459]].",
        ],
        "mechanism": [
            "It mainly acts in skeletal muscle, where it slows the folate cycle and purine production. This activates AMPK, a key energy sensor that is also switched on by exercise [[25738459]].",
        ],
        "findings": [
            "In mice, MOTS-c prevented age-related and high-fat-diet insulin resistance and diet-induced obesity [[25738459]].",
            "Reviews describe research interest in aging, heart disease, insulin resistance and inflammation, all in animal or lab models [[36761202]].",
            "In humans, blood MOTS-c levels have been measured, but not changed by treatment. One study found they rose with lipid infusion and fell with insulin [[31066084]].",
        ],
        "safety": [
            "No controlled human trials of MOTS-c treatment have been published, so human safety is unknown.",
        ],
        "related": ["ss-31", "slu-pp-332"],
    },
    {
        "slug": "slu-pp-332", "name": "SLU-PP-332", "aka": ["ERR agonist"],
        "category": "energy", "evidence": "preclinical",
        "kind": "Small molecule (not a peptide), ERR agonist",
        "status": "Not approved for any human use",
        "tagline": "A small-molecule 'exercise mimetic' that turned on endurance-training genes in mice.",
        "overview": [
            "SLU-PP-332 is often grouped with peptides, but it is a synthetic small molecule. It activates the estrogen-related receptors (ERRα, β and γ), which are not estrogen receptors despite the name [[37739806]].",
        ],
        "mechanism": [
            "ERRs control genes for mitochondrial growth, fat burning and oxidative energy production. They drive much of how muscle adapts to aerobic exercise, so activating them mimics part of that response [[41421047]].",
        ],
        "findings": [
            "In obese mice, it raised energy expenditure and fat burning, lowered fat mass and improved insulin sensitivity [[37739806]].",
            "It improved running endurance in mice, but it is not well absorbed when taken by mouth. A newer relative, SLU-PP-915, is orally active [[41421047]].",
        ],
        "safety": [
            "There are no human studies of any kind, so human safety is unknown.",
        ],
        "related": ["mots-c", "ss-31"],
    },
    # -------------------------------------------------------------- nootropic
    {
        "slug": "semax", "sequence": "M E H F P G P", "name": "Semax", "aka": ["ACTH(4-7)-Pro-Gly-Pro", "Met-Glu-His-Phe-Pro-Gly-Pro"],
        "category": "nootropic", "evidence": "limited",
        "kind": "Synthetic ACTH fragment analogue, 7 amino acids",
        "status": "Registered medicine in Russia; not approved in the US",
        "tagline": "A Russian-developed ACTH fragment used for stroke there, studied mainly for brain protection.",
        "overview": [
            "Semax is a seven-amino-acid peptide built from a fragment of ACTH, with a Pro-Gly-Pro tail added for stability. It has no hormonal (cortisol-raising) activity. It is used in Russia in the treatment of ischemic stroke [[34201112]].",
        ],
        "mechanism": [
            "In rat stroke models, Semax shifted brain gene and protein expression toward less inflammation and cell death and more recovery activity [[34201112]] [[28255762]].",
            "Researchers propose its protective effect works partly through communication between the nervous and immune systems [[28255762]].",
        ],
        "findings": [
            "After experimental stroke in rats, it reversed many of the gene-expression changes caused by ischemia [[39767736]].",
            "Most published work comes from Russian research groups and uses animal models. Large Western randomized trials are lacking.",
        ],
        "safety": [
            "Not approved by the FDA, and long-term human safety outside Russian clinical use is not well documented.",
        ],
        "related": ["selank", "ce-123", "pinealon"],
    },
    {
        "slug": "selank", "sequence": "T K P R P G P", "name": "Selank", "aka": ["TP-7", "Thr-Lys-Pro-Arg-Pro-Gly-Pro"],
        "category": "nootropic", "evidence": "limited",
        "kind": "Synthetic tuftsin analogue, 7 amino acids",
        "status": "Registered medicine in Russia; not approved in the US",
        "tagline": "A Russian anxiolytic peptide studied as an add-on to reduce anxiety and benzodiazepine side effects.",
        "overview": [
            "Selank is a synthetic analogue of tuftsin, a small immune peptide, with a Pro-Gly-Pro tail added for stability. It was developed in Russia as an anti-anxiety medicine.",
        ],
        "mechanism": [
            "Its anxiety-reducing effect in animals is described as comparable to benzodiazepines, and researchers think the mechanisms may overlap [[28280289]].",
            "It also has immune effects. In lab tests it suppressed IL-6 gene expression in blood cells from people with depression [[18577961]].",
        ],
        "findings": [
            "In a randomized clinical study, adding Selank to phenazepam (a benzodiazepine) for anxiety disorders reduced side effects like sedation and memory problems [[26356395]].",
            "In rats under chronic stress, Selank alone or with diazepam lowered anxiety behavior [[28280289]].",
        ],
        "safety": [
            "Not approved by the FDA. Published human studies are small and mostly in Russian journals.",
        ],
        "related": ["semax", "kpv"],
    },
    {
        "slug": "ce-123", "name": "CE-123", "aka": ["(S)-CE-123"],
        "category": "nootropic", "evidence": "preclinical",
        "kind": "Small molecule (not a peptide), modafinil analogue",
        "status": "Not approved for any human use",
        "tagline": "A modafinil-derived dopamine reuptake inhibitor that improved memory in rats.",
        "overview": [
            "CE-123 is a synthetic small molecule designed from modafinil to block the dopamine transporter more strongly and selectively [[31841637]].",
        ],
        "mechanism": [
            "It is an atypical dopamine reuptake inhibitor: it raises dopamine in brain areas involved in memory and attention, with only a small, short effect in reward areas linked to addiction [[32443397]].",
        ],
        "findings": [
            "A daily single dose improved memory learning and recall in rats, linked to increased D1 dopamine receptor levels in the hippocampus [[29410048]].",
            "It did not trigger a behavioral marker of drug reward in rats [[32443397]].",
        ],
        "safety": [
            "There are no human studies, so human safety is unknown.",
        ],
        "related": ["semax", "selank"],
    },
    # ----------------------------------------------------------- bioregulator
    {
        "slug": "epitalon", "sequence": "A E D G", "name": "Epitalon", "aka": ["Epithalon", "AEDG", "Ala-Glu-Asp-Gly"],
        "category": "bioregulator", "evidence": "preclinical",
        "kind": "Synthetic tetrapeptide",
        "status": "Not approved for any human use",
        "tagline": "A four-amino-acid pineal peptide best known for activating telomerase in cell studies.",
        "overview": [
            "Epitalon is a four-amino-acid peptide (Ala-Glu-Asp-Gly) modeled on epithalamin, an extract of the pineal gland. Most research comes from the St. Petersburg Institute of Bioregulation and Gerontology [[40141333]].",
        ],
        "mechanism": [
            "Studies report effects on melatonin production, antioxidant activity and telomerase, the enzyme that maintains telomeres at the ends of chromosomes. Reviewers say it is still unclear whether these are its only mechanisms [[40141333]].",
        ],
        "findings": [
            "In human cell lines, epitalon lengthened telomeres in normal cells by raising telomerase activity [[40908429]].",
            "In cattle embryo research, epitalon-activated telomerase improved egg maturation and embryo quality in the lab [[39788414]].",
        ],
        "safety": [
            "Well-controlled human trials are lacking, so human safety and benefit are not established.",
        ],
        "related": ["pinealon", "ghk-cu"],
    },
    {
        "slug": "pinealon", "sequence": "E D R", "name": "Pinealon", "aka": ["EDR peptide", "Glu-Asp-Arg"],
        "category": "bioregulator", "evidence": "preclinical",
        "kind": "Synthetic tripeptide",
        "status": "Not approved for any human use",
        "tagline": "A three-amino-acid 'brain bioregulator' that protected neurons from oxidative stress in lab studies.",
        "overview": [
            "Pinealon is a three-amino-acid peptide (Glu-Asp-Arg) from the same St. Petersburg bioregulator research program as epitalon [[33396470]].",
        ],
        "mechanism": [
            "In cell studies it limited the build-up of reactive oxygen species and reduced cell death under oxidative stress [[21978084]].",
            "Researchers propose it can enter cells and influence gene expression directly, affecting antioxidant enzymes and cell-death proteins [[33396470]] [[21978084]].",
        ],
        "findings": [
            "It protected brain and other cells from oxidative damage in the lab [[21978084]].",
            "In rats, it showed the strongest anti-hypoxia effect among several short peptides tested [[18546825]].",
            "Its developers report improved memory in elderly patients, but these reports are not from large randomized trials [[33396470]].",
        ],
        "safety": [
            "Human safety has not been established in controlled trials.",
        ],
        "related": ["epitalon", "semax"],
    },
]


# Per-compound links into the Peptides 101 classroom (Dec 25, 2026).
# A Peptide Breakdowns lesson where one exists, else the GLP course, else the
# compound's Dosing/Guides lesson. Compounds not listed fall back to their
# category's course link.
_CLS = "https://www.skool.com/peptides-101-9175/classroom/"
_PB, _GLP, _DG = _CLS + "a09bbf42", _CLS + "cda484da", _CLS + "1b1ea851"
_pb = {
    "bpc-157": "9fc98287e7c94bd9973ee0fc07273203", "kpv": "59c8d74913b3481584c166c7601f9f1a",
    "aod-9604": "8acafbe81c10431f8a17e9142414f3b2", "semax": "86092c463a6d40d9b3a089a4b2093453",
    "sermorelin": "7a2b1d5d3e2941abbaf22605218c81b6", "ghk-cu": "b84f1abe0d1143b0be9185f30ee9c7f6",
    "tesamorelin": "c4887a7ce3a54803bf5e0f3bcf046a1c", "afamelanotide": "f96f13135729432cbf29b4484ec650b9",
    "melanotan-ii": "c9d75fb990b54e8f9eda2caea1e46d9d", "nad": "2628f715aef04ac5bdda24cf3af2a5b1",
    "cagrilintide": "065da59621204c5db6350ee92b0a4985", "5-amino-1mq": "41c9dfd0134c414883f6053b2494526f",
    "cerebrolysin": "62dd6e38aae84d388ace45b0d6e0c0b1", "pt-141": "c486a204d01642dd99f9e253ff93ea31",
    "kisspeptin": "0ffa40b262464434966e856a6d24ccbd", "thymosin-alpha-1": "17aa0dee4f884a1ab4557fe4062f0228",
    "cjc-1295": "fbce3598735e41cd80bad0e17ffc6934", "ss-31": "84b4d70b41114006925c68f146ca7f23",
    "ara-290": "a54b6f9ac0984c7294f5f6c4d780d0ee", "mots-c": "7127afbcc70b45dd9693aefceb9a8dbe",
    "foxo4-dri": "8e53b709dfb140c49dbdf458c54bebbe", "mk-677": "439ab812090646608352b71a8b4d5419",
    "dihexa": "69bcff47d4f2447f80dc551a470ba12f", "tb-500": "2bdc8348c87f40fe84ae5d56f6148692",
    "dsip": "d43822de0bf54fb7b71cd6629ceaf6ed", "slu-pp-332": "518c90a55bac438b89646d4729c14cba",
    "ll-37": "97a50f388daf488eae040cb020d98b22", "pinealon": "d999884f311349d9be34616122ce77be",
    "epitalon": "8544b0111cb24973980d44341f586518", "ipamorelin": "0b494e0bf1e342858b64b19b828522b5",
}
_dg = {
    "selank": "92113659fbf54823a47dd386d79134ba", "ghrp-2": "b3a54c99b9a64207ab05de9d04be1fa9",
    "ghrp-6": "4888d497c2514237890328a42460cfe5", "gonadorelin": "c0cb70a5eb33454090c6231f745415d7",
    "igf-1-lr3": "c7625b6bc1454d4ebd69e32bc332de0d", "oxytocin": "b45013589c4e4b5298478ab3ee45783c",
    "pe-22-28": "270f9456cbf24be28f57610faac82225", "ce-123": "bafa6c90adbf47779d3e3bc9cb28b629",
}
SKOOL_LESSONS = {s: ("Peptide Breakdowns", f"{_PB}?md={m}") for s, m in _pb.items()}
SKOOL_LESSONS.update({s: ("Dosing/Guides", f"{_DG}?md={m}") for s, m in _dg.items()})
SKOOL_LESSONS["mazdutide"] = ("The Ultimate GLP Course", f"{_GLP}?md=9bc56f53418e4f158d020d54d1077be9")
for _s, _m in (("semaglutide", "8fa87053415d4fd38d748274946512c5"), ("tirzepatide", "b7108540d5ce4bd799a829a27826226b"),
               ("retatrutide", "aad7271cb06f468385c56fd59243d484"), ("survodutide", "e9e10798526d4e56800ca9cdcc777dfe")):
    SKOOL_LESSONS[_s] = ("The Ultimate GLP Course", f"{_GLP}?md={_m}")
for _k in ("healing", "gh", "hormone", "immune", "skin"):
    CATEGORIES[_k]["url"] = _PB
CATEGORIES["glp"]["url"] = _GLP

# Batch 6/7 pages (Dec 25, 2026)
for _s, _m in (("adamax", "e9d834bc1981465f97f9ba854ac488ac"), ("atx-304", "3cff4648693544aea286fb13cdba9cd5"),
               ("pnc-27", "4ee81a9f2e354424b06a6c4c8afba59a"), ("glutathione", "e8be41255b5449a49937431a9bde4a1c"),
               ("vip", "8ec8738d8d1d4132a3182cef53b2b592")):
    SKOOL_LESSONS[_s] = ("Peptide Breakdowns", f"{_PB}?md={_m}")
for _s, _m in (("bromantane", "b1e1229b89574ee0aec522ec3bc17077"), ("cartalax", "30239d2375c54d4b902fb0113c1102b2"),
               ("cjc-1295-no-dac", "56208c9ed81c4fa29ad9848878bcb30a"), ("cortagen", "3b4be99c9836442fa808ff663ace980a"),
               ("eloralintide", "823ad282d3b0460b8f3d47b17c0020f5"), ("hcg", "6058a828b58543baa81e89e6311195e7"),
               ("l-carnitine", "ff62f15bccef46b2a420b009aa784bd7"), ("livagen", "d940fe4f7fea4a2d8869152a47ecd4fb"),
               ("nefiracetam", "2aa226d8ce0b42d8af2b72028741739a"), ("ovagen", "5afe8a8d398a40bea4fc3737e0a0168c"),
               ("prostamax", "2b0b32ffc4184e3cbfd9db2a6e381b67"), ("slu-pp-915", "d6a4013842e54e12bb7f34386d4a7535"),
               ("snap-8", "72badc2384d34b349cd98a94647816e4"), ("testagen", "e1e9583900be40d4bdceb55720439fc5"),
               ("vesugen", "b0ed38560b6f4dc5b88294b3a4ba19af")):
    SKOOL_LESSONS[_s] = ("Dosing/Guides", f"{_DG}?md={_m}")

# Nootropics 101 course (Dec 25, 2026)
CATEGORIES["nootropic"]["url"] = _CLS + "5c7173f2"

# Every compound with a Dosing/Guides lesson links to it (Jake, Dec 26, 2026)
_DOSING = {
    '5-amino-1mq': '8d920f44d4314f3bb413afa70d059f11',
    '9-me-bc': '561cd16f31ba4d3ab12a6c35d8de0eac',
    'adamax': 'd74fba7431424eae9963f7a293f0a34d',
    'afamelanotide': '4b131a7feb564de8afa7d43f096a955e',
    'alpha-gpc': 'ddffe48edc554505863fc034f174848e',
    'amycretin': '4f1ed92d3551495d8457141af2a3842e',
    'aod-9604': '26dac7ac28dc48bc85a67ff27ce40b9b',
    'ara-290': '90502306118045c4ac73fc100a1dcaa4',
    'armodafinil': '78c436f3910140b7a87ca007cae8560e',
    'atx-304': '7a63b410c5984aa0bf3957e06259fd1b',
    'bam15': '287387ec0fcf4450ade48f076c151103',
    'bemethyl': '3d8a520a404d4b16a6dc70d2e4c4033b',
    'bpc-157': '52041568f7b44b81bcea2f356a957520',
    'bromantane': 'b1e1229b89574ee0aec522ec3bc17077',
    'cagrilintide': '3a12eb6b75354bb38b17b06d8b17daed',
    'cartalax': '30239d2375c54d4b902fb0113c1102b2',
    'ce-123': 'bafa6c90adbf47779d3e3bc9cb28b629',
    'cerebrolysin': '5aaf5baac9814ff1b50abe556c8ab58f',
    'citicoline': 'b983f5bb83c84db5b9688b42ae9173bd',
    'cjc-1295': 'e9cc43e2ef9b4b6ba148dfecc07fd15c',
    'cjc-1295-no-dac': '56208c9ed81c4fa29ad9848878bcb30a',
    'cortagen': '3b4be99c9836442fa808ff663ace980a',
    'cortexin': '53a7b59c965d4876bb32f9787b2e55bd',
    'dihexa': '7ebb0544bd7a46e3a067a5bce145624c',
    'donepezil': 'a51ef536ab1647389c0f95826bb5f79c',
    'dsip': '5d90a36e992a4862a301c311bd35a19f',
    'dulaglutide': '0cab7591627140d0bc6f8800e266d351',
    'eloralintide': '823ad282d3b0460b8f3d47b17c0020f5',
    'epitalon': '9bae0083e63b45839e3e21240fc39d80',
    'foxo4-dri': '24472ad0f8a34c7c91160085dd2419d8',
    'ghk-cu': '1889c84ce3ad4110a05cfb9c810a47fe',
    'ghrp-2': 'b3a54c99b9a64207ab05de9d04be1fa9',
    'ghrp-6': '4888d497c2514237890328a42460cfe5',
    'glutathione': 'ae79620527e94f79a27a33662a2f258a',
    'gonadorelin': 'c0cb70a5eb33454090c6231f745415d7',
    'hcg': '6058a828b58543baa81e89e6311195e7',
    'hexarelin': '0e121490779a40dfa668d07a90b197cf',
    'humanin': '625c844cae2c456198c2f7306c8047d5',
    'idebenone': 'd2983909e9014a6fb94c3bef0697c628',
    'igf-1-lr3': 'c7625b6bc1454d4ebd69e32bc332de0d',
    'ipamorelin': 'f947e9e425af445cb61125e8bdcf7f0d',
    'j-147': '9f188449f466410a90063ad270a483d9',
    'kisspeptin': '2a3e79acc653415689c168e9baa8d378',
    'kpv': '0cc4519c57604bd2bc8ba7b4d7cab92a',
    'l-carnitine': 'ff62f15bccef46b2a420b009aa784bd7',
    'l-theanine': '80a9efc59e514f9884cd254868751a36',
    'larazotide': '60653bd67ac04e74a22f026d3f88f867',
    'liraglutide': 'fd2238ba687549cea2a37255662a1c0a',
    'livagen': 'd940fe4f7fea4a2d8869152a47ecd4fb',
    'll-37': '894795b75685459f814b62cc37139ae9',
    'magnesium-l-threonate': '4da9e870c816478194e5c6e6566c8af0',
    'maridebart-cafraglutide': '423a6fad80084b6387069b135dd8ca99',
    'mazdutide': '291a756b32914959954e53f4bc1bf1b7',
    'mecasermin': '94d625be94ca433b87c639611fdc6a78',
    'melanotan-ii': 'd2bbe53f9aa2443b8ded5e99855a5564',
    'mk-677': '6792ce5a105348e681ab4206fd8440fd',
    'modafinil': '89b65ea82b144798a4bba197b9367922',
    'mots-c': '28752db52b324723b8de0d8c09b8f32d',
    'n-acetyl-selank': '27f69117019542f986160c02414cabf1',
    'n-acetyl-semax': 'cb6294b0a00e426c9a58cfdc28af971d',
    'nac': 'c42b161540e747649845a3ce59260a66',
    'nad': 'a2dbc533f8a24fa3845f882668a4a834',
    'nefiracetam': '2aa226d8ce0b42d8af2b72028741739a',
    'nicotinamide-riboside': 'f225d0ee6c30446bae8405277da8a130',
    'nmn': '2ef49b086f594d0190ffcfac0841d9b7',
    'noopept': 'a843f5f5fc6945fda48099f297caa35d',
    'orforglipron': '99f85166f3514707911ba4d6491a12f3',
    'ovagen': '5afe8a8d398a40bea4fc3737e0a0168c',
    'oxytocin': 'b45013589c4e4b5298478ab3ee45783c',
    'pe-22-28': '270f9456cbf24be28f57610faac82225',
    'phenylpiracetam': 'b43c8142d22242deb14bededd9e1363a',
    'pinealon': '0f44e9118eba4ec6a9e82ad41bdf9846',
    'pnc-27': 'c4e75e54482b4a9f8583cc8e0696d0b0',
    'pramlintide': '2d1f50d58b054ee3976f52c0bae34867',
    'prostamax': '2b0b32ffc4184e3cbfd9db2a6e381b67',
    'pt-141': 'f2ae39d781364654a0a17d97be742249',
    'retatrutide': '9f228ce8cccd40d6a9f9037a3d89e72f',
    'rhodiola': '9c3eca7b0d1b44f69fd881ca13ded09d',
    'selank': '92113659fbf54823a47dd386d79134ba',
    'semaglutide': '2f47d9cdc6014c9c9bf605cb91c0cbd0',
    'semax': 'c41a4acdbfba4b89855c69d816086412',
    'sermorelin': '5e532cdadf534f5eb8579d968200ae4f',
    'slu-pp-332': '2327d35ad3b149f486258f1ff15d4665',
    'slu-pp-915': 'd6a4013842e54e12bb7f34386d4a7535',
    'snap-8': '72badc2384d34b349cd98a94647816e4',
    'ss-31': '8ce4396fa3c440189a87716023bc99d6',
    'survodutide': '8445559bc4ec41d490e478affc7aa3b1',
    'tb-500': 'd44711269b5a4020aef5d16d05b1d882',
    'tesamorelin': '839b85cab1f34c3eb16f3369202edf2b',
    'tesofensine': '72b5d6acf7ff474bb34fc18036e05c23',
    'testagen': 'e1e9583900be40d4bdceb55720439fc5',
    'thymalin': '9bfcf12213a743daa4dbb732043767ef',
    'thymosin-alpha-1': '942d73db7a1745fca480a2875b198412',
    'tirzepatide': '93efa2f3ad094536b4e46ba8d9c9f864',
    'urolithin-a': '4bed2b0740504466855dc658a5318d5b',
    'vesugen': 'b0ed38560b6f4dc5b88294b3a4ba19af',
    'vip': '0553d027a3ed43a9b189a8bb0df0d8d2',
}
for _s, _m in _DOSING.items():
    SKOOL_LESSONS[_s] = ("Dosing/Guides", f"{_DG}?md={_m}")

# Dosing lessons for the Dec 26 batch (added Dec 27, 2026)
for _s, _m in {'bpn14770': 'ab7940f1a886440a9c8d262c1ed9f3bf', 'cl-316243': 'b04f5b152dde46b6bae3c089ff5b0c73',
               'fasoracetam': 'efafcfed55cd48939a2c660538b6209c', 'kw-6356': '7f5447743d8b432e8a35556f6639b5f5'}.items():
    SKOOL_LESSONS[_s] = ("Dosing/Guides", f"{_DG}?md={_m}")
for _s, _m in {'ashwagandha': '8cc90c3ed9284cd3ae56e641b196f22f', 'berberine': '6c294b02619545c88fcd5c752121191e',
               'coq10': '9108c872364341fc8fc3bd6be6d43f55', 'creatine': '5e093178925c4fe4a479cfb4d674e5ec',
               'dhea': 'aacfd80b66e04afb8eb78e5ba047d596', 'huperzine-a': '9192fbe15cc24b1ab22be05d7a4ccd5a',
               'ergothioneine': 'e1f4190c4fa14f9bbd1e836b32e7af0a', 'lions-mane': '8b96229f663649d19172a1bc41e7e71a',
               'tongkat-ali': '5ad5a0633e364c61a7bb9b41b3f8ee99', 'tudca': 'ddac53a0265c492faf6b086a8821a0bd'}.items():
    SKOOL_LESSONS[_s] = ("Supplements", f"{_CLS}4d4262ca?md={_m}")

# Tanning section (Jake, Dec 27, 2026)
CATEGORIES["tanning"] = {"icon": "sun", "glow": "#f59e0b", "label": "Tanning & melanocortins",
                         "course": "Peptide Breakdowns", "url": SKOOL_CLASSROOM}

# AHK-Cu has a Peptide Breakdowns lesson (Dec 27, 2026)
SKOOL_LESSONS["ahk-cu"] = ("Peptide Breakdowns", f"{_PB}?md=7b5bd49b2ce34381a25e79aedcb2b9cb")

# Blends section (Jake, Dec 27, 2026): slug, name, ingredient slugs, other ingredients without a page, Dosing/Guides md
CATEGORIES["blend"] = {"icon": "dna", "glow": "#c084fc", "label": "Blends",
                       "course": "Dosing/Guides", "url": SKOOL_CLASSROOM}
EVIDENCE["blend"] = {"label": "Untested combination", "tone": "low",
                     "desc": "No published study tests this combination; the evidence shown is for each ingredient on its own."}
BLENDS = [
    ("glow-blend", "GLOW Blend", ["bpc-157", "tb-500", "ghk-cu"], [], "86582a2cd3fd4e50b9744a6d85b2b8ff"),
    ("klow-blend", "KLOW Blend", ["bpc-157", "tb-500", "kpv", "ghk-cu"], [], "1a189347b6b747ffbd99d3afdce04c1d"),
    ("wolverine-blend", "Wolverine Blend", ["bpc-157", "tb-500"], [], "0330686f9e654d38909e5f60cc6dff8c"),
    ("tesamorelin-ipamorelin", "Tesamorelin + Ipamorelin", ["tesamorelin", "ipamorelin"], [], "68fdd57079104f47a64d291fcfbc2fe5"),
    ("cjc-1295-ipamorelin", "CJC-1295 + Ipamorelin", ["cjc-1295-no-dac", "ipamorelin"], [], "9436bbdc891941ed88aa73fb7cb2498d"),
    ("phoenix-blend", "Phoenix Blend", ["kpv", "ghk-cu"], [], "049c636a4e164643b77d0f496df501c2"),
    ("lipo-c", "Lipo-C", ["l-carnitine"], ["methionine", "choline", "dexpanthenol"], "18b7f81ec0b04eed9c93cb519561d98f"),
    ("deadpool-blend", "Deadpool Blend", ["cartalax", "bpc-157", "tb-500"], [], "a17891fc0be4417488d77bc0dc7c23fe"),
    ("semax-selank-blend", "Semax + Selank Blend", ["semax", "selank"], [], "aea74716ecbe487299f2977e1885079c"),
    ("fantastic-4-blend", "Fantastic 4 Blend", ["cartalax", "bpc-157", "tb-500", "kpv"], [], "f4b9d04979e940a89bd2fdef98b943ca"),
    ("beast-blend", "Beast Blend", ["cartalax", "bpc-157", "tb-500", "kpv", "ghk-cu"], [], "58c9f25cab34469183454b68a5b509e9"),
]
for _b in BLENDS:
    SKOOL_LESSONS[_b[0]] = ("Dosing/Guides", f"{_DG}?md={_b[4]}")

# Anabolics & SARMs section (Jake, Dec 30, 2026): education only, no dosing, no shop links
CATEGORIES["anabolic"] = {"icon": "dumbbell", "glow": "#ef4444", "label": "Anabolics & SARMs",
                          "course": "Anabolics", "url": SKOOL_CLASSROOM}

# Existing Anabolics 101 lessons (course ed321130), linked Dec 31, 2026
_AN = _CLS + "ed321130"
for _s, _m in {'oxymetholone': '2df437edcd50487f84275b5c6da63bb1', 'oxandrolone': 'd2d49f45ba0b4ee5a3d3ed05bc28fd77',
               'methandrostenolone': 'daa4ec29dc3747188838ee4f0cf571e6', 'testosterone': '25f02539930b40a1a93e584c6c4e1fa4',
               'fluoxymesterone': 'ae9b775161004b08aca42abd21a332e5', 'trenbolone': '8dc8bdf8cff54f51a0ab0f4314796f51',
               'drostanolone': '0f07e6043e964316bd423c43b94f35d1', 'methenolone': '957bd1b5c69a4f18afacc8e038eebc36',
               'stanozolol': '431e17f7bb54400c84d80f57880ea85f'}.items():
    SKOOL_LESSONS[_s] = ("Anabolics 101", f"{_AN}?md={_m}")

# Batch 19-24 lessons published Dec 31, 2026
CATEGORIES["anabolic"]["course"] = "Anabolics 101"
for _s, _m in {'piracetam': '5a8bf91ca6214205bab127f44a2fd273', 'sulbutiamine': '1bdb2e6a4da54f89833c37b4600505e2', 'vinpocetine': '32f480689a5641219203067ab1a623dc', 'bacopa-monnieri': '5c6d75504b6f43afaabde9fa960a2dc0', 'galantamine': 'db4d3e49f3ae457cbb3156a19b1832c2', 'memantine': '9e57c9d6d0d94800a84f8e1d5da1d64a', 'selegiline': '9f19ca8ff72c490993ed7a05d49510df', 'tropisetron': 'cb515da4ae1f4b8297ce6274f73476e0', '7-8-dhf': '09f0e51f8be44a8d97afc849478bde71', 'p21': '8b37d8b531d04f85bd3045257caa8ae8', 'cutamesine': '26b420222c404b9fbde84fcb010aa806', 'acd856': '24ffb50f66ec49eda15dc9dc3dcd2687', 'gts-21': '9ee2a3ccbd6f4632940777e94c2961aa', 'ipidacrine': 'd75635c8185f4827921a3017a559bbc9', 'nicergoline': '5b8822e8b0b043778547e2eb8cc34e4d', 'hopantenic-acid': '1faf696c2bfe43da885045ceab893138', 'etifoxine': '09e61100eb8a4a6cacd139a2b0e8a983', 'taltirelin': '020964f8a9d94f4ca6e74239453b5bc8', 'sarcosine': '205f444caede4e11b917107a899115a2', 'paraxanthine': '65e7f8774b1e4de3b4e9c3bc19cd8f1c', 'agmatine': 'd636d545223c40ce9a7b777cbbe3b0b8', 'pqq': 'c80a0ecd5d8d4b519267e00cbc971b4f'}.items():
    SKOOL_LESSONS[_s] = ("Nootropics 101", f"{_CLS}5c7173f2?md={_m}")
for _s, _m in {'nandrolone': '2882ddb0632b41ff8450599b73864424', 'boldenone': '0ee086b161c4420eb2507ab15927984d', 'trestolone': '7d1c998ac4844c01bdc5e1516dd0a31b', 'mibolerone': 'bb6733a58f984f4cbf23e87b55118d74', 'chlorodehydromethyltestosterone': '897478a496154bfebbc79ef6d7a9cfa1', 'enobosarm': '3e7a7c3fccf34cf99f068a25347d407d', 'rad-140': 'd5efad110b504295a54153725afef909', 'andarine': '18080cd32abb4c638514f22606f32e2d', 'yk-11': '84bc2116abba4687be81b2af9e83b7a1', 'acp-105': 'f5b39e74695d46d0a8ee5450d2f695ee', 'gsk2881078': '559d6ee04f3947d6bd0ee1c6e5f711d3', 'lgd-3303': 'c4c37ec224154cda97ad3d6ae89a820d', 'lgd-2226': '99c9d88fb7d5428ea0bb06b5bf25444e'}.items():
    SKOOL_LESSONS[_s] = ("Anabolics 101", f"{_AN}?md={_m}")
