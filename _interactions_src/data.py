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
    "propecia": {"title": "PROPECIA (finasteride) 1 mg prescribing information", "where": "FDA label, rev. 7/2022",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/020788s030lbl.pdf"},
    "avodart": {"title": "AVODART (dutasteride) prescribing information", "where": "FDA label, rev. 1/2020",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/021319s032lbl.pdf"},
    "fda-5ari": {"title": "FDA Drug Safety Communication: 5-alpha reductase inhibitors may increase the risk of a more serious form of prostate cancer",
                 "where": "FDA drug safety communication, 9 June 2011",
                 "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-5-alpha-reductase-inhibitors-5-aris-may-increase-risk-more-serious"},
    "arimidex": {"title": "ARIMIDEX (anastrozole) prescribing information", "where": "FDA label, rev. 12/2024",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/020541s036lbl.pdf"},
    "aromasin": {"title": "AROMASIN (exemestane) prescribing information", "where": "FDA label, rev. 12/2024",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/020753s025lbl.pdf"},
    "hayes-ai": {"title": "Aromatase inhibition in the human male reveals a hypothalamic site of estrogen feedback",
                 "where": "J Clin Endocrinol Metab, 2000 (PMID 10999781)", "url": "https://doi.org/10.1210/jcem.85.9.6795"},
    "helo-clomi": {"title": "A randomized prospective double-blind comparison trial of clomiphene citrate and anastrozole in raising testosterone in hypogonadal infertile men",
                   "where": "J Sex Med, 2015 (PMID 26176805)", "url": "https://doi.org/10.1111/jsm.12944"},
    "clomid": {"title": "Clomid (clomiphene citrate) tablets label", "where": "FDA label via DailyMed, rev. 8/2023",
               "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2ca373c1-4dba-4126-8616-5c533d606fe5"},
    "winlevi": {"title": "WINLEVI (clascoterone) cream prescribing information", "where": "FDA label, rev. 3/2022",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/213433Orig1s002lbl.pdf"},
    "dostinex": {"title": "DOSTINEX (cabergoline) prescribing information", "where": "FDA label, rev. 4/2025",
                 "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/020664s016lbl.pdf"},
    "jardiance": {"title": "JARDIANCE (empagliflozin) prescribing information", "where": "FDA label via DailyMed, rev. 1/2026",
                  "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565"},
    "sustain9": {"title": "Semaglutide once weekly as add-on to SGLT-2 inhibitor therapy in type 2 diabetes (SUSTAIN 9)",
                 "where": "Lancet Diabetes Endocrinol, 2019 (PMID 30833170)", "url": "https://doi.org/10.1016/S2213-8587(19)30066-X"},
    "duration8": {"title": "Exenatide once weekly plus dapagliflozin once daily versus either alone (DURATION-8)",
                  "where": "Lancet Diabetes Endocrinol, 2016 (PMID 27651331)", "url": "https://doi.org/10.1016/S2213-8587(16)30267-4"},
    "dayvigo": {"title": "DAYVIGO (lemborexant) prescribing information", "where": "FDA label, rev. 2/2025",
                "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/212028s011lbl.pdf"},
    "telmisartan-label": {"title": "Telmisartan tablets prescribing information", "where": "FDA label via DailyMed, rev. 9/2023",
                          "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=20a60231-64f0-4751-aa81-6c0e64334179"},
    "entyce": {"title": "ENTYCE (capromorelin) oral solution label", "where": "FDA veterinary label via DailyMed, rev. 8/2025",
               "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0a403b74-72be-4f90-a069-d747caea1247"},
    "capromorelin-human": {"title": "Effects of an oral growth hormone secretagogue in older adults",
                           "where": "J Clin Endocrinol Metab, 2009 (PMID 19174493)", "url": "https://doi.org/10.1210/jc.2008-0632"},
    "huperzine-cochrane": {"title": "Huperzine A for Alzheimer's disease (Cochrane systematic review)",
                           "where": "Cochrane Database Syst Rev, 2008 (PMID 18425924)", "url": "https://doi.org/10.1002/14651858.CD005592.pub2"},
    "mkc231": {"title": "MKC-231, a choline uptake enhancer: mode of action in the enhancement of high-affinity choline uptake",
               "where": "J Neural Transm, 2008 (PMID 18461273)", "url": "https://doi.org/10.1007/s00702-008-0049-0"},
    "berberine-ampk": {"title": "Berberine, a natural plant product, activates AMP-activated protein kinase with beneficial metabolic effects",
                       "where": "Diabetes, 2006 (PMID 16873688)", "url": "https://doi.org/10.2337/db06-0006"},
    "berberine-cyp": {"title": "Repeated administration of berberine inhibits cytochromes P450 in humans",
                      "where": "Eur J Clin Pharmacol, 2012 (PMID 21870106)", "url": "https://doi.org/10.1007/s00228-011-1108-2"},
    "berberine-cyclosporin": {"title": "Effects of berberine on the blood concentration of cyclosporin A in renal transplanted recipients",
                              "where": "Eur J Clin Pharmacol, 2005 (PMID 16133554)", "url": "https://doi.org/10.1007/s00228-005-0952-3"},
    "ace083": {"title": "Follistatin-based ligand trap ACE-083 induces localized hypertrophy of skeletal muscle",
               "where": "Scientific Reports, 2019 (PMID 31388039)", "url": "https://doi.org/10.1038/s41598-019-47818-w"},
    "ace083-fshd": {"title": "Randomized phase 2 study of ACE-083, a muscle-promoting agent, in facioscapulohumeral muscular dystrophy",
                    "where": "Muscle & Nerve, 2022 (PMID 35428982)", "url": "https://doi.org/10.1002/mus.27558"},
    "lee-follistatin": {"title": "Regulation of myostatin activity and muscle growth",
                        "where": "PNAS, 2001 (PMID 11459935)", "url": "https://doi.org/10.1073/pnas.151270098"},
    "follistatin-bmd": {"title": "A phase 1/2a follistatin gene therapy trial for Becker muscular dystrophy",
                        "where": "Molecular Therapy, 2015 (PMID 25322757)", "url": "https://doi.org/10.1038/mt.2014.200"},
    "basaria-lgd": {"title": "The safety, pharmacokinetics, and effects of LGD-4033, a novel nonsteroidal oral selective androgen receptor modulator, in healthy young men",
                    "where": "J Gerontol A Biol Sci Med Sci, 2013 (PMID 22459616)", "url": "https://doi.org/10.1093/gerona/gls078"},
    "fda-sarms": {"title": "FDA warns of use of selective androgen receptor modulators (SARMs) among teens and young adults",
                  "where": "FDA consumer update",
                  "url": "https://www.fda.gov/consumers/consumer-updates/fda-warns-use-selective-androgen-receptor-modulators-sarms-among-teens-young-adults"},
    "t2-trb1": {"title": "3,5-T2 is an alternative ligand for the thyroid hormone receptor beta-1",
                "where": "Endocrinology, 2013 (PMID 23736295)", "url": "https://doi.org/10.1210/en.2013-1030"},
    "t2-mice": {"title": "3,5-diiodo-L-thyronine exerts thyromimetic effects on the hypothalamus-pituitary-thyroid axis, body composition and energy metabolism in male diet-induced obese mice",
                "where": "Endocrinology, 2015 (PMID 25322465)", "url": "https://doi.org/10.1210/en.2014-1604"},
    "gc1": {"title": "A high-affinity subtype-selective agonist ligand for the thyroid hormone receptor",
            "where": "Chemistry & Biology, 1998 (PMID 9653548)", "url": "https://doi.org/10.1016/s1074-5521(98)90168-5"},
    "gc1-cardiac": {"title": "The thyroid hormone receptor-beta-selective agonist GC-1 differentially affects plasma lipids and cardiac activity",
                    "where": "Endocrinology, 2000 (PMID 10965874)", "url": "https://doi.org/10.1210/endo.141.9.7681"},
    "ppard-agonists": {"title": "Novel selective small molecule agonists for peroxisome proliferator-activated receptor delta",
                       "where": "Bioorg Med Chem Lett, 2003 (PMID 12699745)", "url": "https://doi.org/10.1016/s0960-894x(03)00207-5"},
    "adrafinil-hair": {"title": "Identification of adrafinil and its main metabolite modafinil in human hair",
                       "where": "Forensic Sciences Research, 2020 (PMID 33457050)", "url": "https://doi.org/10.1080/20961790.2019.1704482"},
    "aod9604-mice": {"title": "The effects of human GH and its lipolytic fragment (AOD9604) on lipid metabolism following chronic treatment in obese mice",
                     "where": "International Journal of Obesity, 2001 (PMID 11673763)", "url": "https://doi.org/10.1038/sj.ijo.0801740"},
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
    "tadalafil": ["pde5", "cyp3a4-substrate", "oral"],
    "ru58841": ["ar-antagonist"],
    "pyrilutamide": ["ar-antagonist"],
    # other orals in the library
    "5-amino-1mq": ["oral"],
    "bam15": ["oral"],
    "gw501516": ["ppar-delta", "oral", "rodent-cancer"],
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
    # androgen pathway: 5-alpha-reductase inhibitors and receptor blockers
    "finasteride": ["5ar-inhibitor", "oral"],
    "dutasteride": ["5ar-inhibitor", "oral"],
    "clascoterone": ["ar-antagonist"],
    # aromatase inhibitors and the SERM
    "anastrozole": ["aromatase-inhibitor", "hpg-axis", "oral"],
    "exemestane": ["aromatase-inhibitor", "hpg-axis", "cyp3a4-substrate", "oral"],
    "clomiphene": ["hpg-axis", "oral"],
    # selective androgen receptor modulator
    "lgd-4033": ["hpg-suppress", "oral"],
    # myostatin and activin pathway
    "ace-031": ["myostatin-pathway"],
    "ace-083": ["myostatin-pathway"],
    "follistatin-344": ["myostatin-pathway"],
    # thyroid hormone analogues
    "t2": ["thyromimetic", "oral"],
    "sobetirome": ["thyromimetic", "oral"],
    # PPAR-delta
    "gw0742": ["ppar-delta", "oral"],
    # cardiovascular
    "telmisartan": ["bp-lowering", "oral"],
    # sleep
    "lemborexant": ["cns-depressant", "cyp3a4-substrate", "oral"],
    # metabolic
    "empagliflozin": ["sglt2", "oral"],
    "berberine": ["ampk", "cyp-inhibitor", "oral"],
    # cholinergic
    "huperzine-a": ["anticholinesterase", "cholinergic", "oral"],
    "coluracetam": ["cholinergic", "oral"],
    # growth hormone secretagogue approved for animals
    "capromorelin": ["ghrp", "glucose-raising", "oral"],
    # converts to modafinil in the body
    "adrafinil": ["stimulant", "oral"],
    # taken by mouth, which is what the absorption-timing rules turn on
    "coq10": ["oral"],
    "creatine": ["oral"],
    "ergothioneine": ["oral"],
    "tudca": ["oral"],
    "dhea": ["oral"],
    "cabergoline": ["oral"],
    "tongkat-ali": ["oral"],
    "ashwagandha": ["oral"],
    "apigenin": ["oral"],
    "lions-mane": ["oral"],
    "fasoracetam": ["oral"],
    "bpn14770": ["oral"],
    "kw-6356": ["oral"],
    "cms-121": ["oral"],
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
    {
        "a": "5ar-inhibitor", "b": "ar-antagonist", "verdict": "overlap",
        "title": "Cutting DHT and blocking the receptor it acts on",
        "text": "Finasteride and dutasteride work upstream of the receptor. Finasteride's label reports about 65% "
                "suppression of DHT within a day of a 1 mg tablet; dutasteride's reports a median fall of about 94% at "
                "one year. An androgen receptor antagonist works at the other end, blocking the receptor DHT binds to. "
                "Both aim at the same signal from different points, so the second is not adding a new mechanism. No "
                "published study has given a 5-alpha-reductase inhibitor together with a topical androgen receptor "
                "antagonist, in people or in animals, so the combination is untested rather than established.",
        "sources": ["propecia", "avodart", "kx826"],
    },
    {
        "a": "5ar-inhibitor", "b": "5ar-inhibitor", "verdict": "overlap",
        "title": "Two 5-alpha-reductase inhibitors",
        "text": "Both block the same enzyme step, so the second mostly repeats the first. Their labels also report a "
                "modest rise in testosterone that stays inside the normal range: about 15% on finasteride 1 mg, and a "
                "median 19 to 26% on dutasteride over four years. The FDA's 2011 safety communication about a more "
                "serious form of prostate cancer was written about this class, not about one of them.",
        "sources": ["propecia", "avodart", "fda-5ari"],
    },
    {
        "a": "aromatase-inhibitor", "b": "aromatase-inhibitor", "verdict": "overlap",
        "title": "Two aromatase inhibitors",
        "text": "Both block the same enzyme. Anastrozole's label reports oestradiol down about 80% after 14 days; "
                "exemestane's reports suppression of at least 85 to 95% at 25 mg. No study has given two together. One "
                "difference is worth knowing: exemestane is cleared mainly by CYP3A4 and its label doubles the dose "
                "when a strong inducer is on board, while anastrozole's label expects no clinically relevant CYP "
                "interaction. Both labels are written for postmenopausal women with breast cancer, and neither "
                "contains male data.",
        "sources": ["arimidex", "aromasin"],
    },
    {
        "a": "hpg-suppress", "b": "hpg-axis", "verdict": "caution",
        "title": "Suppressing your own testosterone while trying to raise it",
        "text": "In the only published human trial of LGD-4033, 21 days at up to 1 mg a day lowered total "
                "testosterone, free testosterone, SHBG and FSH in a dose-related way, while LH did not meaningfully "
                "change; everything recovered by day 56. The other side of this pair is taken to push the same axis "
                "up. Nobody has given them together, so the net result is unknown, and the trial ran for three weeks "
                "at doses well below what is commonly sold.",
        "sources": ["basaria-lgd", "hpg-axis"],
    },
    {
        "a": "myostatin-pathway", "b": "myostatin-pathway", "verdict": "caution",
        "title": "Two compounds aimed at the myostatin pathway",
        "text": "These converge on one ligand pool. ACE-031 is a soluble activin receptor that traps myostatin, "
                "activin A, activin B and GDF-11 before they reach the receptor; ACE-083 is a follistatin fusion built "
                "to stay in the muscle it is injected into and neutralise the same set; follistatin itself binds and "
                "blocks myostatin's access to that receptor. No study in people or animals has given two of them "
                "together. The known hazard in this class came from trapping those ligands body-wide: the ACE-031 "
                "trial in boys with Duchenne was stopped over nosebleeds and dilated surface blood vessels.",
        "sources": ["ace031", "ace083", "lee-follistatin"],
    },
    {
        "a": "thyromimetic", "b": "thyromimetic", "verdict": "overlap",
        "title": "Two thyroid hormone analogues",
        "text": "Both act at thyroid hormone receptors, so the second repeats the first. Sobetirome is a high-affinity "
                "agonist selective for the beta receptor; T2 behaves as a lower-affinity ligand at that same beta "
                "receptor in cell work. In rats the beta-selective design lowered cholesterol without raising heart "
                "rate, but it still moved TSH, so selectivity does not spare the pituitary feedback loop. No human "
                "combination data exists for either.",
        "sources": ["gc1", "gc1-cardiac", "t2-trb1"],
    },
    {
        "a": "ppar-delta", "b": "ppar-delta", "verdict": "overlap",
        "title": "Two PPAR-delta agonists",
        "text": "GW501516 and GW0742 came out of the same chemistry programme and hit the same receptor, GW0742 at "
                "about 1 nanomolar with roughly a thousand-fold selectivity over the other PPAR subtypes. Running both "
                "is duplication rather than a stack, and no study in any species has given two PPAR-delta agonists "
                "together.",
        "sources": ["ppard-agonists"],
    },
    {
        "a": "pde5", "b": "bp-lowering", "verdict": "documented",
        "title": "A PDE5 inhibitor with a blood-pressure medicine",
        "text": "Tadalafil's label tells doctors to discuss its potential to add to the blood-pressure-lowering effect "
                "of antihypertensive medicines, and gives figures: against placebo, supine blood pressure fell a "
                "further 8/4 mmHg in people taking an angiotensin receptor blocker, which is the class telmisartan "
                "belongs to. Separately, and more seriously, the label contraindicates tadalafil with any organic "
                "nitrate.",
        "sources": ["cialis", "telmisartan-label"],
    },
    {
        "a": "cyp-inhibitor", "b": "cyp3a4-substrate", "verdict": "documented",
        "title": "Berberine with something cleared by CYP3A4",
        "text": "Two weeks of berberine in healthy volunteers raised exposure to midazolam, a standard CYP3A4 marker, "
                "by about 40%, and in kidney transplant patients berberine raised ciclosporin blood levels about 29%, "
                "with trough levels up 88%. The authors of the human study concluded that drug interactions should be "
                "considered when berberine is taken. It matters most where the gap between a working level and a "
                "harmful one is narrow.",
        "sources": ["berberine-cyp", "berberine-cyclosporin"],
    },
    {
        "a": "anticholinesterase", "b": "anticholinesterase", "verdict": "caution",
        "title": "Two cholinesterase inhibitors",
        "text": "Both block the same enzyme, so acetylcholine builds up by the same route twice. No published study "
                "has given two cholinesterase inhibitors together in people, so there is no measured ceiling and no "
                "measured side-effect profile for the pair. In its own trials huperzine A's side effects were mild and "
                "no different from control, though the Cochrane review of it found only one study of adequate quality "
                "and size.",
        "sources": ["huperzine-cochrane", "aricept"],
    },
    {
        "a": "cns-depressant", "b": "stimulant", "verdict": "caution",
        "title": "A sleep drug against something that keeps you awake",
        "text": "Lemborexant's label calls it a central nervous system depressant that can impair daytime wakefulness "
                "even when taken as prescribed, and it is a controlled substance. Stimulants pull the other way. "
                "Nobody has studied the pair, so this is reasoning from opposite directions rather than a measured "
                "result. Worth knowing alongside it: lemborexant is cleared by CYP3A4 and its label says to avoid "
                "strong or moderate CYP3A inducers, which some wakefulness drugs are.",
        "sources": ["dayvigo", "modafinil-dm"],
    },
    {
        "a": "glp1", "b": "sglt2", "verdict": "studied",
        "title": "GLP-1 agonist plus an SGLT2 inhibitor",
        "text": "This class pairing has real human trial data. Semaglutide added on top of an SGLT2 inhibitor in 302 "
                "adults cut HbA1c by a further 1.42 percentage points and weight by 3.8 kg over 30 weeks against "
                "placebo, with gastrointestinal side effects in 37.3% against 13.2%. Starting exenatide and "
                "dapagliflozin together in 695 people beat either alone and reported no major or minor hypoglycaemia. "
                "Neither trial used these exact molecules. Empagliflozin's own label notes the hypoglycaemia risk "
                "rises when it is combined with insulin or a sulfonylurea, which is a different pairing again.",
        "sources": ["sustain9", "duration8", "jardiance"],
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
    "lgd-4033": [("Suppressed testosterone and HDL in its one human trial",
                  "Twenty-one days at up to 1 mg a day lowered total testosterone, free testosterone, SHBG and FSH in "
                  "a dose-related way, and lowered HDL cholesterol and triglycerides; LH did not meaningfully change. "
                  "Everything returned to baseline by day 56. That is the only published human trial, it ran three "
                  "weeks, and its top dose was far below what is commonly sold. The FDA has warned consumers about "
                  "SARMs as a class, naming liver injury, heart attack and stroke among reported harms.",
                  ["basaria-lgd", "fda-sarms"])],
    "finasteride": [("Class safety communication on high-grade prostate cancer",
                     "In 2011 the FDA revised the warnings on this class after trials found an increased risk of "
                     "being diagnosed with a more serious form of prostate cancer. The FDA called the risk low. The "
                     "label also reports depression and suicidal ideation in post-marketing reports, which is a lower "
                     "grade of evidence than a warning.", ["fda-5ari", "propecia"])],
    "dutasteride": [("Semen changes, a long half-life and a blood donation rule",
                     "The label reports reduced sperm count, semen volume and motility at 52 weeks, with the effect on "
                     "total sperm count not reversed after 24 weeks of follow-up. Its terminal half-life is about five "
                     "weeks, and the label says not to donate blood until at least six months after the last dose. The "
                     "2011 FDA safety communication on high-grade prostate cancer covers it too.",
                     ["avodart", "fda-5ari"])],
    "clascoterone": [("Adrenal suppression and raised potassium on the label",
                      "Twice-daily use for two weeks suppressed the adrenal stress response in 1 of 20 adults and 2 of "
                      "22 adolescents tested, all of whom recovered four weeks after stopping. A shift from normal to "
                      "raised potassium was seen in 5% of treated subjects. The label has no drug interactions "
                      "section at all, and no data on testosterone, DHT, LH or FSH.", ["winlevi"])],
    "berberine": [("It changes how other things are cleared",
                   "Two weeks of berberine in healthy volunteers raised midazolam exposure about 40% and roughly "
                   "doubled a CYP2C9 marker, and it raised ciclosporin levels in transplant patients. That makes it a "
                   "compound to think about alongside anything else you take, not just the rest of a stack. Its "
                   "metabolic effects were shown in mice, rats and cell lines, not in a mechanism study in people.",
                   ["berberine-cyp", "berberine-cyclosporin", "berberine-ampk"])],
    "lemborexant": [("A controlled substance with next-day driving warnings",
                     "Lemborexant is schedule CIV. Its label says driving ability was impaired in some people taking "
                     "the 10 mg dose and to caution them against next-day driving, and it tells patients not to drink "
                     "alcohol with it. The only contraindication on the label is narcolepsy.", ["dayvigo"])],
    "capromorelin": [("Approved for animals, not people",
                      "Capromorelin's approvals are veterinary: an appetite stimulant for dogs and a weight-loss "
                      "treatment for cats. There is no human approval. It was tested in 395 older adults in a trial "
                      "that was stopped early on a predetermined treatment-effect rule; IGF-1 and peak night-time "
                      "growth hormone rose, lean mass and some physical measures improved, and the reported adverse "
                      "effects were fatigue, insomnia and small rises in fasting glucose, HbA1c and markers of "
                      "insulin resistance.", ["entyce", "capromorelin-human"])],
    "t2": [("Thyromimetic, and the human record is two people",
            "In diet-induced obese mice, T2 suppressed the thyroid axis the way T3 does, lowering T4 and T3, and the "
            "authors reported enlarged hearts and warned against indiscriminate use. The only published human report "
            "is two volunteers, who lost about 4% of body weight at 300 micrograms a day with no change in TSH and no "
            "cardiac effect seen. Two people cannot establish that it is safe for the thyroid or the heart.",
            ["t2-mice", "t2-trb1"])],
    "adrafinil": [("It becomes modafinil in the body",
                   "A single 200 mg oral dose in a volunteer left both adrafinil and modafinil detectable in hair, "
                   "confirming the conversion in people. Modafinil's label documents induction of CYP3A4, reduced "
                   "effectiveness of steroidal contraceptives and lower cyclosporine levels. Nobody has measured "
                   "whether adrafinil does the same, so treating it as if it did is a sensible precaution rather than "
                   "a documented finding.", ["adrafinil-hair", "modafinil-dm"])],
    "cabergoline": [("Heart valve and impulse-control warnings",
                     "The label warns about heart valve disease and fibrosis of the pericardium, lungs and the space "
                     "behind the abdomen, about orthostatic hypotension, and about impulse-control problems including "
                     "compulsive gambling and spending. It contains no human data on LH, FSH, testosterone or "
                     "oestradiol, and names only dopamine-blocking drugs as an interaction.", ["dostinex"])],
    "aod-9604": [("No published human results, twenty years on",
                  "Phase 2a trials were reported as under way in 2002 and no results were ever published in the "
                  "peer-reviewed literature. In mice and rats it reduced weight gain without the rise in blood sugar "
                  "or the fall in insulin sensitivity that whole growth hormone caused, and it does not bind the "
                  "growth hormone receptor. Any claim about what it does to growth hormone, IGF-1 or blood sugar in "
                  "people is unsourced.", ["aod9604-mice"])],
    "exemestane": [("A strong CYP3A4 inducer halves it",
                    "Rifampicin cut exemestane exposure by about 54%, and the label raises the dose from 25 mg to "
                    "50 mg when a strong inducer such as rifampicin, carbamazepine, phenytoin or St John's wort is "
                    "being taken. St John's wort is the one a supplement stack is most likely to hit.", ["aromasin"])],
    "anastrozole": [("The male data is off-label and the big numbers used ten times the dose",
                     "Anastrozole's label is written for postmenopausal women with breast cancer and holds no male "
                     "LH, FSH or testosterone data. The study people cite for a roughly 53% testosterone rise in men "
                     "used 10 mg a day, ten times the label dose. At the label dose in a randomised trial of "
                     "hypogonadal men, testosterone rose on average 408 ng/dL against 571 ng/dL on clomiphene.",
                     ["arimidex", "hayes-ai", "helo-clomi"])],
    "clomiphene": [("No male indication on the label",
                    "The label is for ovulatory dysfunction in women, states that no adequate or well-controlled "
                    "study shows it works for male infertility, and reports testicular tumours and gynecomastia in "
                    "men who have used it. It also documents ovarian hyperstimulation when it was combined with "
                    "gonadotropins, which is the one combination the label addresses. The male evidence comes from "
                    "papers, not the label.", ["clomid", "helo-clomi"])],
    "follistatin-344": [("Every human study is gene therapy, not an injected peptide",
                         "The published human work gave an AAV virus carrying the follistatin gene by direct "
                         "injection into the quadriceps under a trial protocol, in Becker muscular dystrophy and in "
                         "inclusion body myositis. There is no published human trial of injected follistatin protein "
                         "or peptide, which is a different thing from what the trials tested.",
                         ["follistatin-bmd", "lee-follistatin"])],
    "ace-083": [("It grew muscle and did not improve function",
                 "Two phase 2 trials met their muscle-volume endpoint and missed on function: total muscle volume "
                 "rose 16.4% in the biceps in facioscapulohumeral dystrophy with no consistent improvement in "
                 "function or patient-reported measures. Injection-site reactions were the commonest side effect. The "
                 "published record is a failure of benefit, not a safety failure.", ["ace083-fshd", "ace083"])],
    "coluracetam": [("Its mechanism comes from rats, and no human trial is published",
                     "Coluracetam increases high-affinity choline uptake, the rate-limiting step in making "
                     "acetylcholine, by moving more of the choline transporter to the synaptic membrane. That was "
                     "shown in rat brain tissue and cloned transporters, not in people. PubMed indexes no human trial "
                     "of coluracetam at all.", ["mkc231"])],
    "gw0742": [("No human trial of any kind",
                "GW0742 came out of the same programme as GW501516 and hits the same receptor, but there is no "
                "PubMed-indexed human trial of it. Everything known about it is from cells and animals.",
                ["ppard-agonists"])],
}
