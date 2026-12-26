# Data for pyreresearch.com/interactions.html
#
# The checker is rule-based, not a pair-by-pair table. Each compound carries
# mechanism TAGS; each RULE fires on a pair of tags and carries its own
# sources. A pair that matches no rule is reported as "no data found", never
# as safe. FLAGS are single-compound cautions shown for whatever is selected.
#
# Every claim here was checked against the source listed with it (FDA label
# text, FDA safety communication, or a PubMed-indexed paper) in Dec 2026.
# No dosing instructions anywhere.

SOURCES = {
    "wegovy": {"title": "WEGOVY (semaglutide) prescribing information", "where": "FDA label, rev. 1/2026",
               "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/215256s030lbl.pdf"},
    "zepbound": {"title": "ZEPBOUND (tirzepatide) prescribing information", "where": "FDA label, rev. 2/2026",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/217806s042lbl.pdf"},
    "ozempic": {"title": "OZEMPIC (semaglutide) prescribing information", "where": "FDA label, rev. 5/2026",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/209637s038lbl.pdf"},
    "symlin": {"title": "SYMLIN (pramlintide) prescribing information", "where": "FDA label via DailyMed",
               "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4aea30ff-eb0d-45c1-b114-3127966328ff"},
    "calvarysky": {"title": "Drug-drug interactions with GLP-1 receptor agonists: a systematic review",
                   "where": "Drug Safety, 2024 (PMID 38273155)", "url": "https://doi.org/10.1007/s40264-023-01392-3"},
    "skelley": {"title": "Review of GLP-1 receptor agonist drug interactions",
                "where": "J Am Pharm Assoc, 2024 (PMID 37940101)", "url": "https://doi.org/10.1016/j.japh.2023.10.037"},
    "redefine1": {"title": "Coadministered cagrilintide and semaglutide in adults with overweight or obesity (REDEFINE 1)",
                  "where": "New England Journal of Medicine, 2025 (PMID 40544433)", "url": "https://doi.org/10.1056/NEJMoa2502081"},
    "lingvay": {"title": "Semaglutide added to metformin monotherapy: patient-level data from SUSTAIN 2, 3 and 8",
                "where": "J Clin Endocrinol Metab, 2020 (PMID 32827435)", "url": "https://doi.org/10.1210/clinem/dgaa577"},
    "glucagon-rev": {"title": "Glucagon agonism in the treatment of metabolic diseases including type 2 diabetes and obesity",
                     "where": "Diabetes Obes Metab, 2024 (PMID 38853300)", "url": "https://doi.org/10.1111/dom.15693"},
    "mk677-trial": {"title": "Effects of an oral ghrelin mimetic on body composition and clinical outcomes in healthy older adults",
                    "where": "Annals of Internal Medicine, 2008 (PMID 18981485)", "url": "https://doi.org/10.7326/0003-4819-149-9-200811040-00003"},
    "ghs-review": {"title": "Growth hormone secretagogue therapy: a review",
                   "where": "Sexual Medicine Reviews, 2018 (PMID 28400207)", "url": "https://doi.org/10.1016/j.sxmr.2017.02.004"},
    "hex-ghrh": {"title": "Interaction of the growth hormone releasing peptide hexarelin with somatostatin",
                 "where": "Clinical Endocrinology, 1997 (PMID 9425393)", "url": "https://doi.org/10.1046/j.1365-2265.1997.3121128.x"},
    "ghrp2-ghrh": {"title": "Growth hormone response to GHRP-2 with GHRH in critically ill adults",
                   "where": "J Clin Endocrinol Metab, 1997 (PMID 9024260)", "url": "https://doi.org/10.1210/jcem.82.2.3736"},
    "ghrp-selectivity": {"title": "Effects of GHRP-2 and hexarelin on GH, prolactin, ACTH and cortisol levels in man",
                         "where": "Peptides, 1997 (PMID 9285939)", "url": "https://doi.org/10.1016/s0196-9781(97)00016-8"},
    "ipamorelin": {"title": "Ipamorelin, the first selective growth hormone secretagogue",
                   "where": "Eur J Endocrinol, 1998 (PMID 9849822)", "url": "https://doi.org/10.1530/eje.0.1390552"},
    "ghsr-desens": {"title": "Desensitization and endocytosis mechanisms of ghrelin-activated growth hormone secretagogue receptor 1a",
                    "where": "Endocrinology, 2004 (PMID 14576181)", "url": "https://doi.org/10.1210/en.2003-0974"},
    "ghrp-desens2": {"title": "Growth hormone-releasing peptides: clinical and basic aspects",
                     "where": "Eur J Endocrinol, 1997 (PMID 9186261)", "url": "https://doi.org/10.1530/eje.0.1360445"},
    "increlex": {"title": "INCRELEX (mecasermin) prescribing information", "where": "FDA label, 2025",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/021839s033lbl.pdf"},
    "genotropin": {"title": "GENOTROPIN (somatropin) prescribing information", "where": "FDA label, 2025",
                   "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/020280s108lbl.pdf"},
    "rapamune": {"title": "RAPAMUNE (sirolimus) prescribing information", "where": "FDA label",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/021083s065%2C021110s084lbl.pdf"},
    "igf-mtor": {"title": "The role of IGF-1-induced PI3K/Akt/FoxO1/mTORC1 signalling",
                 "where": "Arch Dermatol Res, 2019 (PMID 30859308)", "url": "https://doi.org/10.1007/s00403-019-01908-x"},
    "mtor-feedback": {"title": "mTORC1 inhibition overactivates PI3K/AKT by favouring IGF-1/IGF-1R autocrine signalling",
                      "where": "Haematologica, 2010 (PMID 19951971)", "url": "https://doi.org/10.3324/haematol.2009.013797"},
    "igf-cancer": {"title": "Nutrition, GH/IGF-1 signaling, and cancer",
                   "where": "Endocr Relat Cancer, 2024 (PMID 39166749)", "url": "https://doi.org/10.1530/ERC-23-0048"},
    "thymosin": {"title": "Thymosin alpha-1 and the restoration of immune system homeostasis",
                 "where": "Future Microbiology, 2017 (PMID 28106477)", "url": "https://doi.org/10.2217/fmb-2016-0125"},
    "mb-fda": {"title": "FDA Drug Safety Communication: serious CNS reactions possible when methylene blue is given to patients taking certain psychiatric medications",
               "where": "FDA, 2011", "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-serious-cns-reactions-possible-when-methylene-blue-given-patients"},
    "g6pd": {"title": "Review and drug therapy implications of glucose-6-phosphate dehydrogenase deficiency",
             "where": "Am J Health Syst Pharm, 2018 (PMID 29305344)", "url": "https://doi.org/10.2146/ajhp160961"},
    "nuvigil": {"title": "NUVIGIL (armodafinil) prescribing information", "where": "FDA label",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021875s023lbl.pdf"},
    "modafinil-dm": {"title": "Modafinil tablets prescribing information", "where": "FDA label via DailyMed",
                     "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e88310cc-f356-4efa-9e61-9db583671904"},
    "cialis": {"title": "CIALIS (tadalafil) prescribing information", "where": "FDA label",
               "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2016/021368s027lbl.pdf"},
    "aricept": {"title": "ARICEPT (donepezil) prescribing information", "where": "FDA label",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2012/020690s035,021720s008,022568s005lbl.pdf"},
    "eph-caf": {"title": "Thermogenic synergism between ephedrine and caffeine in healthy volunteers",
                "where": "Metabolism, 1991 (PMID 2000046)", "url": "https://doi.org/10.1016/0026-0495(91)90117-f"},
    "phentermine": {"title": "ADIPEX-P (phentermine) prescribing information", "where": "FDA label via DailyMed",
                    "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0f0e5a0c-9ae1-45ad-8e9f-47170a037c68"},
    "rhodiola-mao": {"title": "Monoamine oxidase inhibition by Rhodiola rosea L. roots",
                     "where": "J Ethnopharmacol, 2009 (PMID 19168123)", "url": "https://doi.org/10.1016/j.jep.2009.01.007"},
    "tesofensine": {"title": "Tesofensine, a monoamine reuptake inhibitor, in advanced Parkinson disease (ADVANS)",
                    "where": "Archives of Neurology, 2008 (PMID 18474731)", "url": "https://doi.org/10.1001/archneur.65.5.577"},
    "cymbalta": {"title": "CYMBALTA (duloxetine) prescribing information", "where": "FDA label",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2015/021427s046lbl.pdf"},
    "vyleesi": {"title": "VYLEESI (bremelanotide) prescribing information", "where": "FDA label via DailyMed",
                "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f1d0c1b5-2f39-4bad-a6a4-0066e3ad5dcf"},
    "mt2-nevi": {"title": "Alpha-melanocyte-stimulating hormone-induced eruptive nevi",
                 "where": "Archives of Dermatology, 2009 (PMID 19380666)", "url": "https://doi.org/10.1001/archdermatol.2008.623"},
    "mt2-unselective": {"title": "Melanotan II: a potent and unselective agonist of human melanocortin receptors",
                        "where": "J Med Chem, 2022 (PMID 35188390)", "url": "https://doi.org/10.1021/acs.jmedchem.1c01848"},
    "copper-upper": {"title": "Regulatory frameworks for copper considering chronic exposures of the population",
                     "where": "Am J Clin Nutr, 2008 (PMID 18779310)", "url": "https://doi.org/10.1093/ajcn/88.3.863S"},
    "ghk-chelate": {"title": "GHK peptide as a natural modulator of multiple cellular pathways",
                    "where": "Aging Pathobiol Ther, 2020 (PMID 35083444)", "url": "https://doi.org/10.31491/apt.2020.03.014"},
    "nad-review": {"title": "Emerging strategies, applications and challenges of targeting NAD+ in the clinic",
                   "where": "Nature Aging, 2025 (PMID 40926126)", "url": "https://doi.org/10.1038/s43587-025-00947-6"},
    "metformin-ampk": {"title": "Role of AMP-activated protein kinase in mechanism of metformin action",
                       "where": "J Clin Invest, 2001 (PMID 11602624)", "url": "https://doi.org/10.1172/JCI13505"},
    "narkar": {"title": "AMPK and PPARdelta agonists are exercise mimetics",
               "where": "Cell, 2008 (PMID 18674809)", "url": "https://doi.org/10.1016/j.cell.2008.06.051"},
    "gw-cancer": {"title": "PPARbeta/delta, a potential target in pulmonary hypertension blighted by cancer risk",
                  "where": "Pulmonary Circulation, 2019 (PMID 30351241)", "url": "https://doi.org/10.1177/2045894018812053"},
    "hpg-axis": {"title": "The hypothalamus-pituitary-gonad axis: tales of mice and men",
                 "where": "Metabolism, 2018 (PMID 29223677)", "url": "https://doi.org/10.1016/j.metabol.2017.11.018"},
    "pregnyl": {"title": "PREGNYL (chorionic gonadotropin) prescribing information", "where": "FDA label via DailyMed",
                "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=dc604794-6dd6-43a7-85fa-2f04ed325c33"},
    "enclomiphene": {"title": "Enclomiphene citrate: a non-steroidal estrogen receptor antagonist for secondary hypogonadism",
                     "where": "Expert Opin Pharmacother, 2016 (PMID 27337642)", "url": "https://doi.org/10.1080/14656566.2016.1204294"},
    "kx826": {"title": "What's new in therapy for male androgenetic alopecia?",
              "where": "Am J Clin Dermatol, 2023 (PMID 36169916)", "url": "https://doi.org/10.1007/s40257-022-00730-y"},
    "bpc-angio": {"title": "BPC-157 as a potential agent for tissue repair: a narrative review",
                  "where": "2025 review (PMID 40789979)", "url": "https://pubmed.ncbi.nlm.nih.gov/40789979/"},
    "dihexa-addf": {"title": "Cognitive Vitality report: Dihexa",
                    "where": "Alzheimer's Drug Discovery Foundation, 2021", "url": "https://www.alzdiscovery.org/uploads/cognitive_vitality_media/Dihexa_1.pdf"},
    "dihexa-retraction": {"title": "Retraction: the procognitive and synaptogenic effects of angiotensin IV-derived peptides",
                          "where": "J Pharmacol Exp Ther, 2025 (PMID 40312093)", "url": "https://doi.org/10.1016/j.jpet.2025.103567"},
    "ace031": {"title": "Myostatin inhibitor ACE-031 treatment of ambulatory boys with Duchenne muscular dystrophy",
               "where": "Muscle & Nerve, 2017 (PMID 27462804)", "url": "https://doi.org/10.1002/mus.25268"},
    "nefiracetam-dog": {"title": "Testicular toxicity induced in dogs by nefiracetam",
                        "where": "Reproductive Toxicology, 2004 (PMID 15082078)", "url": "https://doi.org/10.1016/j.reprotox.2004.01.008"},
}

# ---------------------------------------------------------------- verdicts
# Ordered worst first. The headline for a selection uses the worst pair.
VERDICTS = {
    "documented": {
        "label": "Documented interaction",
        "short": "documented",
        "tone": "red",
        "desc": "An FDA label, an FDA safety communication or a published clinical finding describes this interaction. "
                "It does not mean the pair is dangerous for everyone, and it does not mean the label was written about "
                "these exact research compounds. Read the source.",
    },
    "caution": {
        "label": "Mechanism-based caution",
        "short": "caution",
        "tone": "amber",
        "desc": "The two work on pathways that plausibly pull against each other or add up. Nobody has published a study "
                "of this pair, so the size of the effect is unknown. This is reasoning from mechanism, not evidence.",
    },
    "timing": {
        "label": "Documented, but it is a timing question",
        "short": "timing",
        "tone": "teal",
        "desc": "A drug label describes this one, and what it describes is absorption: one compound slows the stomach, "
                "so something swallowed arrives later. Usually that means a lower, later peak rather than less total "
                "drug. It matters most for anything where the exact level counts.",
    },
    "overlap": {
        "label": "Overlapping mechanism",
        "short": "overlap",
        "tone": "blue",
        "desc": "Both act through the same receptor or pathway, so they largely repeat each other rather than adding "
                "something new. Whether the combination adds any benefit has not been tested.",
    },
    "studied": {
        "label": "Studied together in humans",
        "short": "studied",
        "tone": "green",
        "desc": "This pairing, or its drug-class equivalent, has been given to people in published trials. That means "
                "there is real data to read, not that the result was good or that it is safe for you.",
    },
    "nodata": {
        "label": "No data found",
        "short": "no data",
        "tone": "grey",
        "desc": "No published study, label statement or shared mechanism turned up for this pair. No data is not the "
                "same as no interaction, and it is certainly not the same as safe. Most pairs land here because almost "
                "none of these compounds has been tested in combination.",
    },
}

# --------------------------------------------------------------------- tags
# slug -> list of mechanism tags. A compound with no tags still appears in the
# picker; its pairs simply report "no data found".
TAGS = {
    # GLP-1 receptor agonists (including multi-agonists with a GLP-1 arm)
    "semaglutide": ["glp1", "gastric-delay", "tc-cell"],
    "liraglutide": ["glp1", "gastric-delay"],
    "dulaglutide": ["glp1", "gastric-delay"],
    "exenatide": ["glp1", "gastric-delay"],
    "tirzepatide": ["glp1", "gip", "gastric-delay", "tc-cell"],
    "retatrutide": ["glp1", "gip", "glucagon", "gastric-delay"],
    "orforglipron": ["glp1", "gastric-delay", "oral"],
    "ecnoglutide": ["glp1", "gastric-delay"],
    "efinopegdutide": ["glp1", "glucagon", "gastric-delay"],
    "cotadutide": ["glp1", "glucagon", "gastric-delay"],
    "mazdutide": ["glp1", "glucagon", "gastric-delay"],
    "survodutide": ["glp1", "glucagon", "gastric-delay"],
    "pemvidutide": ["glp1", "glucagon", "gastric-delay"],
    "amycretin": ["glp1", "amylin", "gastric-delay"],
    "maridebart-cafraglutide": ["glp1", "gastric-delay"],
    # amylin analogues
    "cagrilintide": ["amylin", "gastric-delay"],
    "pramlintide": ["amylin", "gastric-delay"],
    "eloralintide": ["amylin", "gastric-delay"],
    "petrelintide": ["amylin", "gastric-delay"],
    # GH axis
    "sermorelin": ["ghrh"],
    "tesamorelin": ["ghrh"],
    "cjc-1295": ["ghrh"],
    "cjc-1295-no-dac": ["ghrh"],
    "ghrp-2": ["ghrp", "cortisol-raising"],
    "ghrp-6": ["ghrp", "cortisol-raising"],
    "hexarelin": ["ghrp", "cortisol-raising"],
    "ipamorelin": ["ghrp"],
    "mk-677": ["ghrp", "oral", "glucose-raising", "cortisol-raising"],
    "somatropin": ["gh-axis", "igf-raising"],
    "igf-1-lr3": ["igf-direct"],
    "igf-1-des": ["igf-direct"],
    "mecasermin": ["igf-direct"],
    "mgf": ["igf-direct", "angiogenic"],
    "peg-mgf": ["igf-direct", "angiogenic"],
    # healing / angiogenic
    "bpc-157": ["angiogenic", "healing"],
    "tb-500": ["angiogenic", "healing"],
    "ghk-cu": ["angiogenic", "healing", "copper"],
    "ahk-cu": ["copper", "healing"],
    "tp-508": ["angiogenic", "healing"],
    "ara-290": ["healing"],
    # immune
    "thymosin-alpha-1": ["immune-stim"],
    "thymulin": ["immune-stim"],
    "thymalin": ["immune-stim"],
    "ll-37": ["immune-stim"],
    # mTOR / metabolic small molecules
    "rapamycin": ["mtor-inhibitor", "immunosuppress", "cyp3a4-substrate", "oral", "wound-healing-risk"],
    "metformin": ["ampk", "oral", "glucose-lowering"],
    "aicar": ["ampk"],
    "atx-304": ["ampk", "oral"],
    # NAD
    "nad": ["nad-precursor", "oral"],
    "nmn": ["nad-precursor", "oral"],
    "nicotinamide-riboside": ["nad-precursor", "oral"],
    # nootropics / stimulants
    "methylene-blue": ["maoi", "oral"],
    "modafinil": ["cyp3a4-inducer", "stimulant", "oral"],
    "armodafinil": ["cyp3a4-inducer", "stimulant", "oral"],
    "ce-123": ["stimulant", "oral"],
    "phenylpiracetam": ["stimulant", "oral", "cholinergic"],
    "bromantane": ["stimulant", "oral"],
    "tesofensine": ["stimulant", "serotonergic", "oral"],
    "rhodiola": ["maoi-invitro", "oral"],
    "9-me-bc": ["oral"],
    "donepezil": ["anticholinesterase", "cholinergic", "oral"],
    "alpha-gpc": ["cholinergic", "oral"],
    "citicoline": ["cholinergic", "oral"],
    "aniracetam": ["cholinergic", "oral"],
    "oxiracetam": ["cholinergic", "oral"],
    "pramiracetam": ["cholinergic", "oral"],
    "nefiracetam": ["cholinergic", "oral"],
    "noopept": ["oral"],
    "l-theanine": ["oral"],
    "nac": ["oral"],
    "magnesium-l-threonate": ["oral"],
    "idebenone": ["oral"],
    "emoxypine": ["oral"],
    "picamilon": ["oral"],
    "prl-8-53": ["oral"],
    "bemethyl": ["oral"],
    "j-147": ["oral"],
    "tak-653": ["oral"],
    "nsi-189": ["oral"],
    "dihexa": ["angiogenic", "oral"],
    # melanocortin
    "pt-141": ["melanocortin", "gastric-delay"],
    "melanotan-ii": ["melanocortin", "msh-analogue"],
    "afamelanotide": ["melanocortin", "msh-analogue"],
    "setmelanotide": ["melanocortin"],
    "kpv": [],
    # hormonal axis
    "enclomiphene": ["hpg-axis", "oral"],
    "hcg": ["hpg-axis"],
    "gonadorelin": ["hpg-axis"],
    "kisspeptin": ["hpg-axis"],
    "tadalafil": ["cyp3a4-substrate", "oral"],
    "ru58841": ["ar-antagonist"],
    "pyrilutamide": ["ar-antagonist"],
    # other orals in the library
    "5-amino-1mq": ["oral"],
    "bam15": ["oral"],
    "gw501516": ["oral", "rodent-cancer"],
    "sr9009": ["oral"],
    "slu-pp-332": ["oral"],
    "slu-pp-915": ["oral"],
    "spermidine": ["oral"],
    "fisetin": ["oral"],
    "urolithin-a": ["oral"],
    "l-carnitine": ["oral"],
    "meldonium": ["oral"],
    "glutathione": ["oral"],
    "larazotide": ["oral"],
}

# -------------------------------------------------------------------- rules
# Each rule: the two tags it fires on (a == b means "two from the same group"),
# a verdict, a short title, the explanation, and its sources. "exclude_same"
# stops a rule firing on a compound paired with itself conceptually (e.g.
# amycretin is both glp1 and amylin).
RULES = [
    {
        "a": "glp1", "b": "glp1", "verdict": "documented",
        "title": "Two GLP-1 receptor agonists at once",
        "text": "The labels say not to. Zepbound states that coadministration with any GLP-1 receptor agonist is not "
                "recommended, and the Wegovy label says the same about any other GLP-1 receptor agonist. Neither label "
                "gives a reason, and no trial has tested the combination, so there is no published finding either way "
                "on added benefit or added side effects.",
        "sources": ["zepbound", "wegovy"],
    },
    {
        "a": "glp1", "b": "amylin", "verdict": "studied",
        "title": "GLP-1 agonist plus an amylin analogue",
        "text": "This pairing has real human data. Cagrilintide with semaglutide was tested in a 68-week phase 3 trial "
                "of 3,417 adults with overweight or obesity. Studied is not the same as gentle: in that trial "
                "gastrointestinal side effects hit 79.6% of people on the combination against 39.9% on placebo. The "
                "data belong to one sponsor's program with those two molecules, and do not carry over to any amylin "
                "with any GLP-1.",
        "sources": ["redefine1"],
    },
    {
        "a": "amylin", "b": "amylin", "verdict": "overlap",
        "title": "Two amylin analogues",
        "text": "Both act at the same amylin receptors, so the second repeats the first rather than adding a new "
                "mechanism. No trial has given two amylin analogues together.",
        "sources": ["redefine1"],
    },
    {
        "a": "gastric-delay", "b": "oral", "verdict": "timing",
        "title": "Slowed stomach emptying meets something taken by mouth",
        "text": "Semaglutide's label states that it delays gastric emptying and so has the potential to affect the "
                "absorption of oral medicines. In pharmacokinetic studies this usually shows up as a lower, later peak "
                "rather than less total drug, and a systematic review of these interactions concluded the "
                "change was generally not clinically significant, reserving caution for drugs with a narrow margin "
                "between a working level and a harmful one, and for reduced kidney function. The exception worth "
                "knowing: tirzepatide did significantly reduce oral contraceptive exposure.",
        "sources": ["wegovy", "calvarysky", "skelley"],
    },
    {
        "a": "amylin", "b": "oral", "verdict": "timing",
        "title": "Amylin analogue meets something taken by mouth",
        "text": "Pramlintide slows stomach emptying enough that its label tells patients to take oral medicines that "
                "depend on fast absorption at least 1 hour before, or 2 hours after, the injection. The label scopes "
                "that to drugs where a rapid onset matters, naming painkillers, antibiotics and oral contraceptives, "
                "rather than to everything swallowed.",
        "sources": ["symlin"],
    },
    {
        "a": "glp1", "b": "glucose-lowering", "verdict": "studied",
        "title": "GLP-1 agonist plus metformin",
        "text": "Semaglutide's label describes trials run on a background of metformin, and patient-level data cover "
                "semaglutide added to metformin in type 2 diabetes. This is the best-documented pairing on this page. "
                "Note the trials sit in the diabetes indication; the weight-management labels do not frame metformin "
                "as background therapy.",
        "sources": ["ozempic", "lingvay"],
    },
    {
        "a": "glp1", "b": "glucose-raising", "verdict": "caution",
        "title": "Pulling blood sugar in opposite directions",
        "text": "In a two-year randomised placebo-controlled trial in healthy older adults, MK-677 raised fasting blood "
                "glucose by about 5 mg/dL and insulin sensitivity fell. That is the opposite direction from what a "
                "GLP-1 agonist is taken for. Nobody has measured what happens when both are used, so the net result is "
                "unknown.",
        "sources": ["mk677-trial", "ghs-review"],
    },
    {
        "a": "glucagon", "b": "glp1", "verdict": "overlap",
        "title": "Glucagon arm on top of more GLP-1",
        "text": "Dual GLP-1/glucagon agonists are built so the GLP-1 side offsets glucagon's rise in liver glucose "
                "output; a review of 26 randomised trials found the increases in hepatic glucose production are "
                "largely avoided. The same review reports more side effects with co-agonists than with GLP-1 alone, "
                "and says the balance between the two arms still matters and is not settled.",
        "sources": ["glucagon-rev"],
    },
    {
        "a": "ghrh", "b": "ghrp", "verdict": "studied",
        "title": "GHRH analogue plus a ghrelin-receptor secretagogue",
        "text": "These act on two different receptors and the growth hormone release is synergistic, not just additive, "
                "in human studies. The published work used GHRH(1-29) or sermorelin with hexarelin, GHRP-2 or GHRP-6, "
                "given intravenously in a clinical setting. No human combination study exists for CJC-1295, "
                "tesamorelin, ipamorelin or MK-677 specifically, so applying it to those is extrapolation.",
        "sources": ["hex-ghrh", "ghrp2-ghrh"],
    },
    {
        "a": "ghrp", "b": "ghrp", "verdict": "overlap",
        "title": "Two compounds on the same ghrelin receptor",
        "text": "Both bind GHSR-1a. That receptor desensitises quickly after stimulation and is pulled inside the cell "
                "within about 20 minutes, recycling back slowly, and the growth hormone response shows partial "
                "desensitisation, more with continuous dosing than intermittent. No human study has given two "
                "ghrelin-receptor agonists together, so whether the second adds anything is unmeasured.",
        "sources": ["ghsr-desens", "ghrp-desens2"],
    },
    {
        "a": "ghrp", "b": "cortisol-raising", "verdict": "caution",
        "title": "Stacking the less selective secretagogues",
        "text": "GHRP-2 and hexarelin are not growth-hormone selective in humans: both raise prolactin, ACTH and "
                "cortisol, with an ACTH and cortisol effect similar to CRH itself. MK-677 also raised cortisol over "
                "12 months. Ipamorelin was the selective one, though that finding comes from swine and rats, not "
                "humans. Combining two of the non-selective ones piles that hormonal spillover on top of itself.",
        "sources": ["ghrp-selectivity", "ipamorelin", "mk677-trial"],
    },
    {
        "a": "igf-direct", "b": "ghrp", "verdict": "documented",
        "title": "Direct IGF-1 on top of something raising your own growth hormone",
        "text": "Recombinant IGF-1 drops blood sugar. Its label reports severe hypoglycaemia leading to hypoglycaemic "
                "seizures, requires dosing around a meal, and warns against driving or exercise for two to three hours "
                "after a dose. Adding a compound that raises growth hormone and IGF-1 stacks the same signal from "
                "two directions.",
        "sources": ["increlex"],
    },
    {
        "a": "igf-direct", "b": "ghrh", "verdict": "documented",
        "title": "Direct IGF-1 on top of a GHRH analogue",
        "text": "Recombinant IGF-1's label reports severe hypoglycaemia leading to hypoglycaemic seizures. A GHRH "
                "analogue raises your own growth hormone and therefore your own IGF-1, so the two push the same axis "
                "at once. No study has measured the pair.",
        "sources": ["increlex"],
    },
    {
        "a": "igf-direct", "b": "igf-direct", "verdict": "overlap",
        "title": "Two IGF-1 compounds",
        "text": "Both signal through the IGF-1 receptor, so they repeat one mechanism. The hypoglycaemia warning on "
                "recombinant IGF-1's label applies to the signal, not to the number of compounds carrying it.",
        "sources": ["increlex"],
    },
    {
        "a": "igf-direct", "b": "mtor-inhibitor", "verdict": "caution",
        "title": "Feeding mTOR and blocking it",
        "text": "Sirolimus works by inhibiting mTOR. IGF-1 signals through PI3K and Akt into mTORC1, so the two act on "
                "the same pathway in opposite directions at that node. It is not a clean cancel-out: blocking mTORC1 "
                "has been shown to push PI3K/Akt back up by favouring IGF-1 signalling. No human study has combined "
                "them.",
        "sources": ["rapamune", "igf-mtor", "mtor-feedback"],
    },
    {
        "a": "igf-raising", "b": "mtor-inhibitor", "verdict": "caution",
        "title": "Feeding mTOR and blocking it",
        "text": "Growth hormone raises IGF-1, which signals through PI3K and Akt into mTORC1 — the node sirolimus is "
                "built to inhibit. Same pathway, opposite directions, and no study of the two together.",
        "sources": ["rapamune", "igf-mtor"],
    },
    {
        "a": "ghrp", "b": "mtor-inhibitor", "verdict": "caution",
        "title": "Raising IGF-1 while inhibiting mTOR",
        "text": "Growth hormone secretagogues work by raising growth hormone and, with repeated use, IGF-1, which "
                "signals into mTORC1. Sirolimus inhibits that node. The two aim at the same pathway from opposite "
                "ends; no study has measured the combination.",
        "sources": ["rapamune", "igf-mtor"],
    },
    {
        "a": "healing", "b": "wound-healing-risk", "verdict": "documented",
        "title": "A healing goal against a drug that impairs healing",
        "text": "Sirolimus's label reports impaired or delayed wound healing, a dose-related rise in lymphocele after "
                "kidney transplant, and higher risk of abnormal wound healing above a BMI of 30. The label notes mTOR "
                "inhibitors can block growth factors involved in new blood vessel growth and fibroblast proliferation "
                "— the same processes a repair peptide is taken to support. The label text is about transplant "
                "patients on immunosuppression.",
        "sources": ["rapamune"],
    },
    {
        "a": "immune-stim", "b": "immunosuppress", "verdict": "caution",
        "title": "Stimulating and suppressing the immune system together",
        "text": "Sirolimus carries a boxed warning that immunosuppression may lead to greater susceptibility to "
                "infection and possible lymphoma. Thymosin alpha-1 is used for the opposite purpose, to restore immune "
                "function. No study or label addresses the two together, so this is mechanism reasoning: they point in "
                "opposite directions.",
        "sources": ["rapamune", "thymosin"],
    },
    {
        "a": "maoi", "b": "serotonergic", "verdict": "documented",
        "title": "An MAO inhibitor with a serotonin reuptake inhibitor",
        "text": "Methylene blue is a potent reversible inhibitor of monoamine oxidase A, the enzyme that clears "
                "serotonin. In 2011 the FDA warned that giving it to someone on serotonergic drugs can cause serotonin "
                "syndrome, and advised against it outside life-threatening situations. Tesofensine blocks serotonin, "
                "noradrenaline and dopamine reuptake, and approved drugs in that class are contraindicated with MAO "
                "inhibitors for exactly this reason.",
        "sources": ["mb-fda", "tesofensine", "cymbalta"],
    },
    {
        "a": "maoi-invitro", "b": "serotonergic", "verdict": "caution",
        "title": "Laboratory MAO inhibition with a serotonin reuptake inhibitor",
        "text": "Rhodiola rosea root extracts inhibited monoamine oxidase A by over 90% in a laboratory assay at 100 "
                "micrograms per millilitre. That is a test-tube result: no human study shows Rhodiola inhibits MAO at "
                "blood levels people actually reach, and no case of Rhodiola-related serotonin syndrome turned up. It "
                "is a reason for theoretical caution, not a demonstrated interaction.",
        "sources": ["rhodiola-mao", "cymbalta"],
    },
    {
        "a": "maoi-invitro", "b": "maoi", "verdict": "caution",
        "title": "Two things that inhibit MAO",
        "text": "Methylene blue is a potent MAO-A inhibitor by the FDA's own description. Rhodiola extracts inhibit "
                "MAO-A and MAO-B in laboratory assays, though not demonstrably in people. Stacking them has not been "
                "studied.",
        "sources": ["mb-fda", "rhodiola-mao"],
    },
    {
        "a": "cyp3a4-inducer", "b": "cyp3a4-substrate", "verdict": "documented",
        "title": "A CYP3A inducer with something cleared by CYP3A4",
        "text": "Modafinil and armodafinil induce CYP3A, which speeds clearance of CYP3A4 drugs and lowers their blood "
                "levels. Their labels are explicit that this cuts ethinyl estradiol exposure about 18% and triazolam "
                "about 59%, and advise extra contraception during treatment and for a month after. Tadalafil and "
                "sirolimus are both predominantly cleared by CYP3A4, and both labels show large drops with a strong "
                "inducer. Note the labels call modafinil a weak inducer, not a potent one.",
        "sources": ["nuvigil", "modafinil-dm", "cialis", "rapamune"],
    },
    {
        "a": "anticholinesterase", "b": "cholinergic", "verdict": "caution",
        "title": "A cholinesterase inhibitor with other cholinergic compounds",
        "text": "Donepezil's label expects a synergistic effect when a cholinesterase inhibitor is given with "
                "succinylcholine, similar neuromuscular blockers, or cholinergic agonists such as bethanechol, and "
                "says it is likely to exaggerate succinylcholine-type muscle relaxation during anaesthesia. The label "
                "does not name combining two oral cholinergics, so applying its warning to a racetam or a choline "
                "source is reasoning from the class, not a labelled interaction.",
        "sources": ["aricept"],
    },
    {
        "a": "cholinergic", "b": "cholinergic", "verdict": "overlap",
        "title": "Two cholinergic compounds",
        "text": "Both push the same neurotransmitter system, so they repeat each other more than they add. The "
                "cholinergic side effects people report — headache, nausea, irritability — come from that system "
                "being pushed, and nothing has been published on pairing these specific compounds.",
        "sources": ["aricept"],
    },
    {
        "a": "stimulant", "b": "stimulant", "verdict": "caution",
        "title": "Two stimulants at once",
        "text": "Combining stimulants can raise blood pressure and heart rate more than either alone. In a "
                "placebo-controlled study, ephedrine and caffeine together raised systolic pressure 5 to 7 mmHg above "
                "placebo, five to sevenfold more than adding their separate effects would predict. That was six "
                "subjects on single doses of two different drugs, so it is an illustration rather than a rule for "
                "every pair. Phentermine's label separately says combining it with other weight-loss drugs is not "
                "recommended because the combination has not been established.",
        "sources": ["eph-caf", "phentermine"],
    },
    {
        "a": "melanocortin", "b": "melanocortin", "verdict": "overlap",
        "title": "Two melanocortin receptor agonists",
        "text": "Bremelanotide, afamelanotide and setmelanotide are all approved melanocortin agonists, and melanotan "
                "II is described in the literature as a potent, unselective agonist at human melanocortin receptors. "
                "Bremelanotide's own label says it activates several subtypes non-selectively, with MC1R and MC4R "
                "mattering most. So two of them hit the same receptors. No study has given two together.",
        "sources": ["vyleesi", "mt2-unselective"],
    },
    {
        "a": "msh-analogue", "b": "msh-analogue", "verdict": "caution",
        "title": "Two alpha-MSH analogues and the skin",
        "text": "Case reports describe crops of new atypical moles and darkening of existing ones after synthetic "
                "alpha-MSH analogues. In one report, in a man with a history of melanoma and multiple dysplastic naevi, "
                "the new moles were atypical under the microscope and faded after he stopped. These are case reports: "
                "they show an association and a plausible mechanism, not that these peptides cause melanoma.",
        "sources": ["mt2-nevi"],
    },
    {
        "a": "copper", "b": "copper", "verdict": "caution",
        "title": "Two copper peptides",
        "text": "GHK binds copper with very high affinity and works as the copper chelate, so a copper peptide is a "
                "route of copper delivery. Copper is an essential nutrient that is toxic in excess, and reviewers note "
                "how little data exists to set a tolerable upper intake. Nothing published quantifies copper load from "
                "copper peptides specifically, so the combined load is unstudied rather than shown to be harmful.",
        "sources": ["ghk-chelate", "copper-upper"],
    },
    {
        "a": "nad-precursor", "b": "nad-precursor", "verdict": "overlap",
        "title": "Two routes to the same NAD+ pool",
        "text": "Nicotinamide riboside and nicotinamide mononucleotide are both NAD+ precursors feeding the same "
                "cellular NAD+ pool; reviews treat them as alternative routes to raising that one pool rather than as "
                "separate mechanisms. Taking two is redundancy, not a stack.",
        "sources": ["nad-review"],
    },
    {
        "a": "ampk", "b": "ampk", "verdict": "overlap",
        "title": "Two AMPK activators",
        "text": "Metformin activates AMPK in the liver, and AICAR is an orally active AMPK agonist, so both converge on "
                "the same kinase. What has not been established is any measured effect of taking them together.",
        "sources": ["metformin-ampk", "narkar"],
    },
    {
        "a": "angiogenic", "b": "angiogenic", "verdict": "caution",
        "title": "Several compounds that promote blood vessel growth",
        "text": "These work partly by encouraging new blood vessel growth into poorly supplied tissue. Reviewers of "
                "BPC-157 raise a theoretical concern about use alongside an existing tumour for that reason, and note "
                "it has not been studied. Stacking several such compounds stacks that open question rather than "
                "answering it.",
        "sources": ["bpc-angio"],
    },
    {
        "a": "hpg-axis", "b": "hpg-axis", "verdict": "caution",
        "title": "Pushing the same hormonal axis from several points",
        "text": "These act at different stations on one axis. Kisspeptin works in the hypothalamus on the GnRH pulse "
                "generator; gonadorelin is synthetic GnRH and drives the pituitary to make and release LH and FSH; hCG "
                "acts at the far end, where its action is virtually identical to pituitary LH, on the Leydig cells; "
                "enclomiphene is an oestrogen receptor antagonist that raises testosterone by raising LH and FSH. "
                "Pushing one feedback loop from several points at once is a different thing from pushing it from one, "
                "and no published trial of these combined turned up.",
        "sources": ["hpg-axis", "pregnyl", "enclomiphene"],
    },
    {
        "a": "ar-antagonist", "b": "hpg-axis", "verdict": "caution",
        "title": "Blocking the androgen receptor while raising testosterone",
        "text": "Pyrilutamide (KX-826) is a topical androgen receptor antagonist developed for hair loss, meant to "
                "block the receptor in the scalp without suppressing hormones body-wide. Testosterone acts through "
                "that same receptor, so an antagonist works against a compound taken to raise it. Because these are "
                "designed to stay local, how much they actually oppose each other has not been established.",
        "sources": ["kx826", "enclomiphene"],
    },
]

# ------------------------------------------------------------------- flags
# Single-compound cautions. Shown for each selected compound, separate from
# the pair results, because they are true whether or not anything is stacked.
FLAGS = {
    "semaglutide": [("Boxed warning: thyroid C-cell tumours in rodents",
                     "Semaglutide caused thyroid C-cell tumours in rodents at clinically relevant exposures. The label "
                     "states it is unknown whether it does so in humans, and contraindicates it in anyone with a "
                     "personal or family history of medullary thyroid carcinoma or MEN 2. The label also warns about "
                     "acute pancreatitis, including fatal cases. The rodent finding may be species-specific; the label "
                     "says the human relevance is undetermined.", ["wegovy"])],
    "tirzepatide": [("Boxed warning: thyroid C-cell tumours in rodents",
                     "Tirzepatide caused thyroid C-cell tumours in rats, with the same unknown-in-humans language and "
                     "the same contraindication for medullary thyroid carcinoma or MEN 2, plus a pancreatitis warning. "
                     "Tirzepatide also significantly reduced oral contraceptive exposure, unlike the GLP-1 agonists.",
                     ["zepbound", "skelley"])],
    "pramlintide": [("Boxed warning: severe hypoglycaemia with insulin",
                     "Pramlintide's label carries a boxed warning about severe hypoglycaemia when it is used with "
                     "insulin, and tells patients to time oral drugs that need fast absorption around the injection.",
                     ["symlin"])],
    "mk-677": [("Raises blood glucose and cortisol",
                "Over two years in healthy older adults, fasting glucose rose about 5 mg/dL, insulin sensitivity fell, "
                "and cortisol rose. A class review notes long-term safety, including cancer incidence and mortality, "
                "has not been established.", ["mk677-trial", "ghs-review"])],
    "mecasermin": [("Severe hypoglycaemia; contraindicated with malignancy",
                    "The label reports severe hypoglycaemia leading to hypoglycaemic seizures, and contraindicates it "
                    "in patients with malignant neoplasia or a history of malignancy.", ["increlex"])],
    "somatropin": [("Contraindicated in active malignancy",
                    "Somatropin is contraindicated in the presence of active malignancy, and any pre-existing "
                    "malignancy must be inactive with its treatment complete first. The label also notes an increased "
                    "risk of a second neoplasm in childhood cancer survivors who had cranial irradiation.",
                    ["genotropin", "igf-cancer"])],
    "rapamycin": [("Boxed warning: immunosuppression",
                   "Greater susceptibility to infection and possible lymphoma may result from immunosuppression. The "
                   "label also reports impaired or delayed wound healing, and sirolimus is cleared by CYP3A4 and "
                   "P-glycoprotein, so inducers of those drop its blood level — rifampin cut exposure about 82%.",
                   ["rapamune"])],
    "methylene-blue": [("MAO inhibitor, and a hazard in G6PD deficiency",
                        "The FDA describes methylene blue as a potent reversible MAO inhibitor and warns about "
                        "serotonin syndrome with serotonergic medicines. Reviews of drug safety in G6PD deficiency "
                        "list it among the few drugs to avoid, because it can trigger red blood cell breakdown.",
                        ["mb-fda", "g6pd"])],
    "modafinil": [("Weak CYP3A inducer; affects contraception",
                   "The label describes modafinil as a weak inducer of CYP3A activity, cutting ethinyl estradiol "
                   "exposure about 18% and triazolam about 59%, and advises additional or alternative contraception "
                   "during treatment and for one month after.", ["modafinil-dm"])],
    "armodafinil": [("Weak CYP3A inducer; affects contraception",
                     "The label describes armodafinil as a weak inducer of CYP3A activity, with midazolam exposure "
                     "down about 32%, and advises additional or alternative contraception during treatment and for one "
                     "month after.", ["nuvigil"])],
    "pt-141": [("Transient blood pressure rise, and oral naltrexone",
                "Each dose produced a temporary rise in blood pressure of up to about 6 mmHg systolic with a fall in "
                "heart rate of up to 5 beats per minute, peaking 2 to 4 hours in and usually back to baseline within "
                "12 hours. The label contraindicates it in uncontrolled hypertension or known cardiovascular disease, "
                "and advises against use with oral naltrexone, whose exposure it may significantly decrease.",
                ["vyleesi"])],
    "melanotan-ii": [("Case reports of new and changing moles",
                      "Case reports describe crops of new atypical moles and darkening of existing ones after "
                      "synthetic alpha-MSH analogues, and dermoscopic changes that made telling a mole from a melanoma "
                      "harder. These are case reports, not controlled studies.", ["mt2-nevi"])],
    "afamelanotide": [("Case reports of new and changing moles",
                       "Case reports describe new atypical moles and darkening of existing ones after synthetic "
                       "alpha-MSH analogues. Association and a plausible mechanism, not proof of cause.",
                       ["mt2-nevi"])],
    "tesofensine": [("Triple monoamine reuptake inhibitor, no approved label",
                     "Tesofensine blocks serotonin, noradrenaline and dopamine reuptake. It has no FDA label, so the "
                     "MAO-inhibitor contraindication comes from approved drugs in the same class. Its Parkinson's "
                     "trial reported more gastrointestinal and neuropsychiatric side effects than placebo, especially "
                     "at higher doses.", ["tesofensine", "cymbalta"])],
    "dihexa": [("Proposed mechanism rests on a retracted paper",
                "Dihexa is reported to work by binding hepatocyte growth factor and promoting c-Met signalling, but "
                "the primary paper establishing that was retracted in 2025. Because HGF and c-Met activation is a key "
                "pathway in many cancers, reviewers raise a theoretical tumour-growth concern and note no study has "
                "tested dihexa's long-term safety.", ["dihexa-retraction", "dihexa-addf"])],
    "gw501516": [("Rodent cancer findings",
                  "The developer reported cancers in rats and mice in 104-week studies. Those findings were presented "
                  "as conference abstracts and were never published as full peer-reviewed papers. A clinical trial "
                  "was stopped and warnings issued amid the cancer concerns, and Australia classified the compound as "
                  "a poison in 2018. Animal work since has shown it accelerating tumour progression in some models, "
                  "and the literature on this receptor and human cancer is genuinely mixed.", ["gw-cancer"])],
    "ace-031": [("Trial stopped over bleeding and vascular signals",
                 "The trial in boys with Duchenne muscular dystrophy was stopped after the second dosing regimen over "
                 "nosebleeds and dilated small blood vessels. The paper is explicit that these were not serious or "
                 "severe adverse events, and that non-muscle effects drove the decision.", ["ace031"])],
    "nefiracetam": [("Testicular toxicity in dogs",
                     "Four weeks of very high oral doses in dogs produced moderate to severe seminiferous tubule "
                     "atrophy, reduced sperm motility and more malformed sperm, with testosterone falling after a "
                     "single high dose. Dose per kilogram does not translate to people. Its Japanese application was "
                     "withdrawn in 2002 for insufficient efficacy, not for safety.", ["nefiracetam-dog"])],
    "rhodiola": [("MAO inhibition in the laboratory",
                  "Rhodiola root extracts inhibited MAO-A and MAO-B in a test-tube assay. No human study shows this "
                  "happens at blood levels people reach.", ["rhodiola-mao"])],
    "cagrilintide": [("An amylin analogue, not a GLP-1 agonist",
                      "Worth knowing when reading stack advice online: cagrilintide works at amylin receptors. The "
                      "trial data people cite for it come from pairing it with semaglutide, which supplies the GLP-1 "
                      "side.", ["redefine1"])],
}
