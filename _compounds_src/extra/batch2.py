# Batch 2: growth hormone axis and fat-loss compounds

NEW_COMPOUNDS = [{'slug': 'sermorelin',
  'name': 'Sermorelin',
  'aka': ['Geref', 'GHRH (1-29)-NH2', 'GRF 1-29'],
  'category': 'gh',
  'evidence': 'trials',
  'kind': 'Synthetic GHRH analogue, 29 amino acids',
  'status': 'Formerly FDA-approved (Geref); withdrawn from sale in 2008, not for safety reasons',
  'tagline': "The first 29 amino acids of the body's own growth hormone-releasing hormone, once sold as Geref.",
  'overview': ['Sermorelin is a 29-amino-acid synthetic version of growth hormone-releasing hormone (GHRH), the '
               'hypothalamic signal that tells the pituitary to release growth hormone. It is the shortest synthetic '
               'peptide with the full activity of GHRH [[18031173]].',
               'It was sold in the US as Geref, both as a test of pituitary growth hormone release and as a treatment '
               'for children with idiopathic growth hormone deficiency. The maker stopped selling it in 2008, the FDA '
               'withdrew the approvals in 2009, and the FDA later determined it was not withdrawn for reasons of '
               'safety or effectiveness [[fda-geref-2013]]. Most of its human data come from pediatric growth studies '
               'and small, short trials in older adults.'],
  'mechanism': ['It binds GHRH receptors in the anterior pituitary and specifically stimulates growth hormone '
                'secretion, which in turn raises IGF-1 [[18031173]]. Because it acts upstream of the pituitary, GHRH '
                'treatment raises growth hormone while keeping its normal pulsed release pattern [[1379256]].'],
  'findings': ['In a 6-month randomized trial in 60 children with growth hormone deficiency of hypothalamic origin, '
               'growth was significantly better with growth hormone than with either GHRH(1-29)-NH2 dose (mean height '
               'velocities 9.2 and 9.3 vs 14.6 cm/year) [[8329830]].',
               'In that trial, IGF-1 rose at first during GHRH treatment but then fell back to pretreatment values '
               '[[8329830]].',
               'In 10 healthy older men, two weeks of twice-daily injections at the higher dose raised 24-hour growth '
               'hormone and IGF-1 to levels no different from young men [[1379256]].',
               'In 11 older men, six weeks of single nightly injections raised nocturnal growth hormone but did not '
               'change IGF-1, body composition or muscle histology; two of six strength measures improved '
               '[[9005976]].'],
  'safety': ['In the pediatric trial, 39 of 40 children on GHRH developed antibodies to it, which had almost '
             'disappeared 9 months after stopping; three reported mild injection-site irritation and no serious side '
             'effects were seen [[8329830]].',
             'Short trials in older men reported no significant adverse effects and no change in fasting glucose '
             '[[1379256]] [[9005976]].'],
  'related': ['tesamorelin', 'cjc-1295', 'ipamorelin']},
 {'slug': 'ghrp-2',
  'sequence': 'dA dNal A W dF K',
  'name': 'GHRP-2',
  'aka': ['Pralmorelin', 'KP-102', 'GPA-748', 'Growth hormone-releasing peptide 2'],
  'category': 'gh',
  'evidence': 'limited',
  'kind': 'Synthetic ghrelin-mimetic peptide, 6 amino acids',
  'status': 'Diagnostic agent in Japan; not FDA-approved',
  'tagline': 'A potent ghrelin-mimicking peptide used in Japan as a growth hormone stimulation test.',
  'overview': ['GHRP-2 (pralmorelin) is a small synthetic peptide that mimics ghrelin and strongly stimulates growth '
               'hormone release [[15230633]]. Its main medical role has been diagnostic: in Japan, a GHRP-2 '
               'stimulation test is used to help diagnose adult growth hormone deficiency [[25070016]].',
               'It was in phase II trials in the US for growth hormone deficiency, but that development appears to '
               'have been discontinued [[15230633]]. Published human data are mostly single-dose tests and short '
               'infusions, so long-term safety is unknown.'],
  'mechanism': ['It is a synthetic agonist of the growth hormone secretagogue receptor, the receptor that ghrelin uses '
                '[[15699539]]. Growth hormone secretagogues act at both the pituitary and the hypothalamus, likely by '
                'opposing somatostatin and boosting GHRH-releasing neurons [[11322506]].'],
  'findings': ['Its use as a diagnostic agent rests on a large growth hormone rise in healthy people regardless of '
               'sex, obesity or age, with a much smaller response in people with growth hormone deficiency '
               '[[15230633]].',
               'In 7 lean healthy men, a GHRP-2 infusion increased food intake at a buffet meal by 35.9% compared with '
               'saline, similar to what is seen with ghrelin [[15699539]].',
               'In a retrospective review of 23 adolescents, peak growth hormone responses to the GHRP-2 test were '
               'robust except in organic or genetic deficiency, and the authors suggested the diagnostic cut-off may '
               'need revisiting [[38958228]].'],
  'safety': ['Growth hormone secretagogues are not fully specific for growth hormone: they can slightly raise '
             'prolactin and can raise ACTH and cortisol [[11322506]].',
             'It increases appetite and food intake [[15699539]].',
             "It is in category 2 of the FDA's list of bulk drug substances that may present significant safety risks "
             'in compounding [[fda-bulks]].'],
  'related': ['ghrp-6', 'hexarelin', 'ipamorelin']},
 {'slug': 'ghrp-6',
  'sequence': 'H dW A W dF K',
  'name': 'GHRP-6',
  'aka': ['Growth hormone-releasing hexapeptide', 'Growth hormone-releasing peptide 6'],
  'category': 'gh',
  'evidence': 'limited',
  'kind': 'Synthetic ghrelin-mimetic peptide, 6 amino acids',
  'status': 'Investigational; not FDA-approved',
  'tagline': 'One of the first synthetic growth hormone-releasing peptides, now also studied for tissue protection in '
             'animals.',
  'overview': ['GHRP-6 is a synthetic hexapeptide first described in 1984 as a compound that releases growth hormone '
               'from the pituitary without releasing LH, FSH, TSH or prolactin in those experiments [[6714155]].',
               'It was later recognized as an agonist of the ghrelin receptor [[17076656]]. Most newer research looks '
               'at possible protective effects in organs such as the heart and brain, almost entirely in animals '
               '[[38873418]] [[17076656]].'],
  'mechanism': ['It activates the ghrelin (growth hormone secretagogue) receptor [[17076656]]. In healthy men, '
                'blocking GHRH with an antagonist eliminated most of the growth hormone response to GHRP-6, showing '
                "that it needs the body's own GHRH for most of its effect [[9543138]]."],
  'findings': ['In 9 healthy men, a GHRH antagonist cut the peak growth hormone rise after GHRP-6 from 33.8 to 6.2 '
               'micrograms per liter [[9543138]].',
               'A phase I study in 9 healthy male volunteers measured its pharmacokinetics after single intravenous '
               'doses; the elimination half-life averaged 2.5 hours [[23099431]].',
               'In rats given the cancer drug doxorubicin, GHRP-6 given alongside it prevented ventricular dilation, '
               'preserved heart pumping function and reduced damage to other organs [[38873418]].',
               'In rats, GHRP-6 reduced glutamate-induced cell death in the hypothalamus and cerebellum [[17076656]].'],
  'safety': ['Human data are limited to short studies. In the pharmacokinetic study, four of nine volunteers showed '
             'unexplained concentration spikes during the elimination phase [[23099431]].',
             "It is in category 2 of the FDA's list of bulk drug substances that may present significant safety risks "
             'in compounding [[fda-bulks]].'],
  'related': ['ghrp-2', 'hexarelin', 'ipamorelin']},
 {'slug': 'hexarelin',
  'sequence': 'H 2MeW A W dF K',
  'name': 'Hexarelin',
  'aka': ['Examorelin'],
  'category': 'gh',
  'evidence': 'limited',
  'kind': 'Synthetic growth hormone-releasing peptide, 6 amino acids',
  'status': 'Investigational; not FDA-approved',
  'tagline': 'A strong growth hormone-releasing hexapeptide that also showed direct effects on heart function in small '
             'human studies.',
  'overview': ['Hexarelin is a synthetic growth hormone-releasing hexapeptide '
               '(His-D-2-methyl-Trp-Ala-Trp-D-Phe-Lys-NH2) [[7957536]]. It was studied in the 1990s as a potent growth '
               'hormone secretagogue.',
               'Later work focused on possible direct actions on the heart and blood vessels, apart from growth '
               'hormone release [[25278975]]. Its heart effects in humans come from small single-dose studies, so '
               'long-term cardiac safety is unknown.'],
  'mechanism': ['It activates the growth hormone secretagogue (ghrelin) receptor. It also binds CD36, which has been '
                'proposed as a cardiac receptor that mediates its heart-protective effects [[25278975]].'],
  'findings': ['In a double-blind, placebo-controlled rising-dose study in 12 healthy men, it raised growth hormone in '
               'a dose-dependent way, with a near-maximal response at the highest dose studied [[7957536]].',
               'Over 16 weeks of twice-daily injections, the growth hormone response faded partly but recovered after '
               'stopping, and IGF-1, body fat, lean mass and bone density did not change significantly [[9589671]].',
               'In 24 men with coronary artery disease during bypass surgery, a single dose of hexarelin, but not '
               'GHRH, growth hormone or placebo, promptly increased ejection fraction, cardiac index and cardiac '
               'output [[12144941]].'],
  'safety': ['Growth hormone secretagogues can also raise prolactin, ACTH and cortisol [[11322506]].',
             'With long-term use, its growth hormone effect partly wears off [[9589671]].'],
  'related': ['ghrp-6', 'ghrp-2', 'ipamorelin']},
 {'slug': 'mk-677',
  'name': 'MK-677',
  'aka': ['Ibutamoren', 'Ibutamoren mesylate', 'MK-0677'],
  'category': 'gh',
  'evidence': 'trials',
  'kind': 'Oral non-peptide ghrelin receptor agonist (small molecule)',
  'status': 'Investigational; not approved',
  'tagline': 'An oral ghrelin mimic that raised growth hormone and IGF-1 in trials, with gains in lean mass but not in '
             'strength.',
  'overview': ['MK-677 (ibutamoren) is an orally active small molecule, not a peptide, that mimics ghrelin and '
               'increases growth hormone secretion [[18981485]].',
               'It has been tested in randomized trials in healthy older adults, people with Alzheimer disease, older '
               'hip fracture patients and obese men [[18981485]] [[19015485]] [[21067829]] [[9467542]]. It has not '
               'been approved for any use.'],
  'mechanism': ['It activates the ghrelin (growth hormone secretagogue) receptor and enhances pulsatile growth hormone '
                'release, which raises IGF-1 [[18981485]].'],
  'findings': ['In a 2-year randomized trial in 65 healthy adults aged 60 to 81, it raised growth hormone and IGF-1 to '
               'young-adult levels and increased fat-free mass by 1.1 kg versus a 0.5 kg loss on placebo, but did not '
               'improve strength or function [[18981485]].',
               'In 563 people with mild to moderate Alzheimer disease, 12 months of treatment raised IGF-1 by 72.9% '
               'but did not slow disease progression [[19015485]].',
               'In 123 older hip fracture patients, it improved gait speed but not most other function measures '
               '[[21067829]].',
               'In 24 obese men over 8 weeks, fat-free mass increased but total and visceral fat did not change '
               '[[9467542]].'],
  'safety': ['In older adults, fasting glucose rose by an average of 0.3 mmol/L (5 mg/dL) and insulin sensitivity '
             'fell. Common side effects were increased appetite, mild lower-leg swelling and muscle pain [[18981485]].',
             'In obese men, glucose tolerance worsened on oral glucose testing [[9467542]]. The hip fracture trial was '
             'stopped early because of a safety signal of congestive heart failure in a limited number of patients '
             '[[21067829]].',
             "It is in category 2 of the FDA's list of bulk drug substances that may present significant safety risks "
             'in compounding (listed as ibutamoren) [[fda-bulks]].'],
  'related': ['ipamorelin', 'ghrp-2', 'tesamorelin']},
 {'slug': 'igf-1-lr3',
  'name': 'IGF-1 LR3',
  'aka': ['Long R3 IGF-I', 'LR3IGF-I'],
  'category': 'gh',
  'evidence': 'preclinical',
  'kind': 'Recombinant IGF-1 analogue, 83 amino acids',
  'status': 'Not approved for any human use in the US',
  'tagline': 'A lab-made IGF-1 variant built to escape its binding proteins, used in cell and animal research.',
  'overview': ['IGF-1 LR3 (Long R3 IGF-I) is a modified human IGF-1. Arginine replaces glutamate at position 3, and a '
               '13-amino-acid extension is added to the front end [[7508487]].',
               'It was developed as a research reagent for studying how IGF-1 works [[1378742]]. It has not been '
               'tested in published human trials, so its effects and safety in people are unknown.'],
  'mechanism': ['Its changes reduce binding to IGF-binding proteins, which normally hold IGF-1 in check. In cells that '
                'secrete these binding proteins it was more potent than native IGF-1, but in cells that do not, it was '
                'less potent [[1378742]].'],
  'findings': ['In rats, a 3-day infusion increased small and large intestine weight by about 20% and lengthened '
               'intestinal crypts, while native IGF-1 did not [[8549937]].',
               'In tumor-bearing rats, IGF infusions, especially LR3, increased tumor growth, lowered food intake and '
               'failed to build muscle protein [[8053901]].',
               'In a mouse cancer-cachexia model, it limited muscle loss but accelerated tumor growth [[31285507]].'],
  'safety': ['In two rodent cancer models it sped up tumor growth, which raises concern about cancer risk [[8053901]] '
             '[[31285507]].'],
  'related': ['mecasermin', 'mk-677', 'cjc-1295']},
 {'slug': 'mecasermin',
  'name': 'Mecasermin',
  'aka': ['Increlex', 'rhIGF-1', 'Recombinant human IGF-1'],
  'category': 'gh',
  'evidence': 'approved',
  'kind': 'Recombinant human IGF-1, 70 amino acids',
  'status': 'FDA-approved (growth failure from severe primary IGF-1 deficiency)',
  'tagline': 'Lab-made human IGF-1, approved for children who cannot grow because their bodies do not respond to '
             'growth hormone.',
  'overview': ['Mecasermin is recombinant human IGF-1, the growth factor that growth hormone normally triggers '
               '[[19198769]]. It was approved by the FDA in 2005 [[19707272]].',
               'In the US it is approved for long-term treatment of growth failure in children with severe primary '
               'IGF-1 deficiency, or with growth hormone gene deletion who have developed neutralizing antibodies to '
               'growth hormone [[18481900]]. In these rare conditions, growth hormone treatment does not work '
               '[[19707272]].'],
  'mechanism': ['It replaces missing IGF-1 and acts on IGF-1 receptors directly, bypassing the growth hormone '
                'receptor. It restores only circulating IGF-1, not the IGF-1 made locally in growth plates, which may '
                'be why growth does not fully normalize [[19198769]].'],
  'findings': ['In a noncomparative multicenter trial in 76 children (mean treatment 4.4 years), first-year height '
               'velocity rose from a mean 2.8 to 8.0 cm/year, and growth velocity stayed above baseline for up to 8 '
               'years [[18481900]].',
               'In a European registry of 213 children and adolescents, height SDS increased during treatment, and '
               'gains were maintained through puberty despite puberty starting about 1.5 years late [[35250870]].',
               'In a retrospective cohort, height improved most in the first years of treatment and the growth rate '
               'slowed over time [[39529965]].'],
  'safety': ['Low blood sugar is the most frequent side effect and is controlled by giving it with meals. Other common '
             'effects are enlarged lymphoid tissue (sometimes needing tonsil or adenoid removal), fat gain and '
             'coarsening of facial features [[19198769]].',
             'In one retrospective cohort, 40% of treated patients had hypoglycemia [[39529965]].',
             'IGF-1 blocks programmed cell death, so cancer is a theoretical concern with long-term therapy '
             '[[19198769]].'],
  'related': ['igf-1-lr3', 'mk-677', 'tesamorelin']},
 {'slug': 'aod-9604',
  'sequence': 'Y L R I V Q C R S V E G S C G F',
  'name': 'AOD-9604',
  'aka': ['Anti-Obesity Drug 9604', 'Tyr-hGH(177-191)'],
  'category': 'fatloss',
  'evidence': 'limited',
  'kind': 'Synthetic peptide, 16 amino acids (modified growth hormone fragment)',
  'status': 'Investigational; not approved',
  'tagline': 'A growth hormone tail fragment designed to keep its fat-burning effect, tested for obesity but never '
             'approved.',
  'overview': ['AOD-9604 is a peptide made from the C-terminal end of human growth hormone (amino acids 177 to 191) '
               "with an extra tyrosine at the front. It was reported to mimic growth hormone's fat-breakdown effect "
               'without its effects on blood sugar [[25208511]].',
               'It was developed as an obesity drug and reached phase IIa trials by 2002 [[15134286]], but it was '
               'never approved. Rigorous human safety data are scarce [[41966639]], and the findings below come from '
               'animal studies.'],
  'mechanism': ['In obese mice, it increased fat breakdown (lipolysis) and fat oxidation. Unlike growth hormone, it '
                'did not bind the growth hormone receptor or drive cell proliferation [[11673763]].'],
  'findings': ['In obese mice treated for 14 days, it reduced body weight gain and increased fat oxidation without '
               'causing high blood sugar or lowering insulin secretion, unlike growth hormone [[11673763]].',
               'In obese Zucker rats, oral treatment for 19 days cut body weight gain by more than 50%, increased '
               'fat-tissue lipolysis and did not impair insulin sensitivity [[11146367]].'],
  'safety': ['Rigorous human safety data are scarce [[41966639]].',
             'It is banned in sport by the World Anti-Doping Agency [[25208511]].',
             "On the FDA's bulk drug substances safety list for compounding, it is among the substances withdrawn from "
             'category 2 [[fda-bulks]].'],
  'related': ['5-amino-1mq', 'tesamorelin', 'mots-c']},
 {'slug': '5-amino-1mq',
  'name': '5-Amino-1MQ',
  'aka': ['5-Amino-1-methylquinolinium', '5A1MQ', 'NNMT inhibitor'],
  'category': 'fatloss',
  'evidence': 'preclinical',
  'kind': 'Small-molecule NNMT inhibitor (not a peptide)',
  'status': 'Not approved for any human use in the US',
  'tagline': 'A small molecule that blocks the fat-tissue enzyme NNMT, studied only in cells and mice so far.',
  'overview': ['5-Amino-1MQ (5-amino-1-methylquinolinium) is a small molecule, not a peptide, that inhibits the enzyme '
               'nicotinamide N-methyltransferase (NNMT) [[35013352]].',
               'It has been studied in cells and mice as a possible treatment for obesity and related metabolic '
               'problems [[39161060]]. It has not been tested in published human trials, so its safety in people is '
               'unknown.'],
  'mechanism': ['NNMT uses SAM to add a methyl group to nicotinamide, a building block of NAD+. In mice, knocking down '
                'NNMT in fat and liver raised SAM and NAD+ in fat, increased energy expenditure and protected against '
                'diet-induced obesity [[24717514]].'],
  'findings': ['In a 28-day study in diet-induced obese mice, it dose-dependently limited weight and fat gain, '
               'improved glucose tolerance and insulin sensitivity, and reduced fatty liver [[39161060]].',
               'Combined with a switch to a low-fat diet, it produced much greater fat and weight loss in obese mice '
               'than the diet switch alone [[35013352]].',
               'In 24-month-old mice with a muscle injury, a small-molecule NNMT inhibitor boosted muscle stem cell '
               'activity, and peak muscle torque was about 70% higher than in controls [[30753815]].'],
  'safety': ['A 2021 review noted that clinical trials targeting NNMT had not yet been reported [[34368359]].'],
  'related': ['aod-9604', 'nad', 'slu-pp-332']}]

NEW_REFS = {'11146367': {'pmid': '11146367',
              'doi': '10.1159/000053183',
              'title': 'Metabolic studies of a synthetic lipolytic domain (AOD9604) of human growth hormone',
              'authors': 'Ng FM et al.',
              'journal': 'Horm Res',
              'year': '2000',
              'types': ['Journal Article']},
 '11322506': {'pmid': '11322506',
              'doi': '10.1385/ENDO:14:1:087',
              'title': 'Biologic activities of growth hormone secretagogues in humans',
              'authors': 'Ghigo E et al.',
              'journal': 'Endocrine',
              'year': '2001',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't", 'Review']},
 '11673763': {'pmid': '11673763',
              'doi': '10.1038/sj.ijo.0801740',
              'title': 'Increase of fat oxidation and weight loss in obese mice caused by chronic treatment with human '
                       'growth hormone or a modified C-terminal fragment',
              'authors': 'Heffernan MA et al.',
              'journal': 'Int J Obes Relat Metab Disord',
              'year': '2001',
              'types': ['Comparative Study', 'Journal Article', "Research Support, Non-U.S. Gov't"]},
 '12144941': {'pmid': '12144941',
              'doi': '10.1016/s0014-2999(02)01934-9',
              'title': 'Effects of acute hexarelin administration on cardiac performance in patients with coronary '
                       'artery disease during by-pass surgery',
              'authors': 'Broglio F et al.',
              'journal': 'Eur J Pharmacol',
              'year': '2002',
              'types': ['Clinical Trial',
                        'Comparative Study',
                        'Controlled Clinical Trial',
                        'Journal Article',
                        "Research Support, Non-U.S. Gov't"]},
 '1378742': {'pmid': '1378742',
             'doi': '10.1677/jme.0.0080213',
             'title': 'Novel recombinant fusion protein analogues of insulin-like growth factor (IGF)-I indicate the '
                      'relative importance of IGF-binding protein and receptor binding for enhanced biological potency',
             'authors': 'Francis GL et al.',
             'journal': 'J Mol Endocrinol',
             'year': '1992',
             'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '1379256': {'pmid': '1379256',
             'doi': '10.1210/jcem.75.2.1379256',
             'title': 'Growth hormone (GH)-releasing hormone-(1-29) twice daily reverses the decreased GH and '
                      'insulin-like growth factor-I levels in old men',
             'authors': 'Corpas E et al.',
             'journal': 'J Clin Endocrinol Metab',
             'year': '1992',
             'types': ['Clinical Trial',
                       'Journal Article',
                       'Randomized Controlled Trial',
                       "Research Support, Non-U.S. Gov't",
                       "Research Support, U.S. Gov't, P.H.S."]},
 '15134286': {'pmid': '15134286',
              'doi': None,
              'title': 'AOD-9604 Metabolic',
              'authors': 'Wilding J',
              'journal': 'Curr Opin Investig Drugs',
              'year': '2004',
              'types': ['Journal Article', 'Review']},
 '15230633': {'pmid': '15230633',
              'doi': '10.2165/00126839-200405040-00011',
              'title': 'Pralmorelin: GHRP 2, GPA 748, growth hormone-releasing peptide 2, KP-102 D, KP-102 LN, '
                       'KP-102D, KP-102LN',
              'authors': 'Anonymous',
              'journal': 'Drugs R D',
              'year': '2004',
              'types': ['Journal Article', 'Review']},
 '15699539': {'pmid': '15699539',
              'doi': '10.1210/jc.2004-1719',
              'title': 'Growth hormone releasing peptide-2 (GHRP-2), like ghrelin, increases food intake in healthy '
                       'men',
              'authors': 'Laferrère B et al.',
              'journal': 'J Clin Endocrinol Metab',
              'year': '2005',
              'types': ['Journal Article', "Research Support, U.S. Gov't, P.H.S."]},
 '17076656': {'pmid': '17076656',
              'doi': '10.1111/j.1471-4159.2006.04122.x',
              'title': 'Growth hormone releasing peptide-6 acts as a survival factor in glutamate-induced '
                       'excitotoxicity',
              'authors': 'Delgado-Rubín de Célix A et al.',
              'journal': 'J Neurochem',
              'year': '2006',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '18031173': {'pmid': '18031173',
              'doi': '10.2165/00063030-199912020-00007',
              'title': 'Sermorelin: a review of its use in the diagnosis and treatment of children with idiopathic '
                       'growth hormone deficiency',
              'authors': 'Prakash A, Goa KL',
              'journal': 'BioDrugs',
              'year': '1999',
              'types': ['Journal Article']},
 '18481900': {'pmid': '18481900',
              'doi': '10.2165/00063030-200822030-00004',
              'title': 'Mecasermin',
              'authors': 'Keating GM',
              'journal': 'BioDrugs',
              'year': '2008',
              'types': ['Journal Article', 'Review']},
 '18981485': {'pmid': '18981485',
              'doi': '10.7326/0003-4819-149-9-200811040-00003',
              'title': 'Effects of an oral ghrelin mimetic on body composition and clinical outcomes in healthy older '
                       'adults: a randomized trial',
              'authors': 'Nass R et al.',
              'journal': 'Ann Intern Med',
              'year': '2008',
              'types': ['Journal Article',
                        'Randomized Controlled Trial',
                        'Research Support, N.I.H., Extramural',
                        "Research Support, Non-U.S. Gov't"]},
 '19015485': {'pmid': '19015485',
              'doi': '10.1212/01.wnl.0000335163.88054.e7',
              'title': 'Growth hormone secretagogue MK-677: no clinical effect on AD progression in a randomized trial',
              'authors': 'Sevigny JJ et al.',
              'journal': 'Neurology',
              'year': '2008',
              'types': ['Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial',
                        "Research Support, Non-U.S. Gov't"]},
 '19198769': {'pmid': '19198769',
              'doi': '10.1007/s12325-008-0136-5',
              'title': 'Mecasermin (recombinant human insulin-like growth factor I)',
              'authors': 'Rosenbloom AL',
              'journal': 'Adv Ther',
              'year': '2009',
              'types': ['Journal Article', 'Review']},
 '19707272': {'pmid': '19707272',
              'doi': '10.2147/tcrm.s6178',
              'title': 'Profile of mecasermin for the long-term treatment of growth failure in children and '
                       'adolescents with severe primary IGF-1 deficiency',
              'authors': 'Fintini D et al.',
              'journal': 'Ther Clin Risk Manag',
              'year': '2009',
              'types': ['Journal Article']},
 '21067829': {'pmid': '21067829',
              'doi': '10.1016/j.archger.2010.10.004',
              'title': 'MK-0677 (ibutamoren mesylate) for the treatment of patients recovering from hip fracture: a '
                       'multicenter, randomized, placebo-controlled phase IIb study',
              'authors': 'Adunsky A et al.',
              'journal': 'Arch Gerontol Geriatr',
              'year': '2011',
              'types': ['Clinical Trial, Phase II',
                        'Comparative Study',
                        'Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial']},
 '23099431': {'pmid': '23099431',
              'doi': '10.1016/j.ejps.2012.10.006',
              'title': 'Pharmacokinetic study of Growth Hormone-Releasing Peptide 6 (GHRP-6) in nine male healthy '
                       'volunteers',
              'authors': 'Cabrales A et al.',
              'journal': 'Eur J Pharm Sci',
              'year': '2013',
              'types': ['Clinical Trial, Phase I', 'Journal Article']},
 '24717514': {'pmid': '24717514',
              'doi': '10.1038/nature13198',
              'title': 'Nicotinamide N-methyltransferase knockdown protects against diet-induced obesity',
              'authors': 'Kraus D et al.',
              'journal': 'Nature',
              'year': '2014',
              'types': ['Journal Article', 'Research Support, N.I.H., Extramural', "Research Support, Non-U.S. Gov't"]},
 '25070016': {'pmid': '25070016',
              'doi': '10.2176/nmc.ra.2014-0088',
              'title': 'Adult growth hormone deficiency: current concepts',
              'authors': 'Fukuda I et al.',
              'journal': 'Neurol Med Chir (Tokyo)',
              'year': '2014',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't", 'Review']},
 '25208511': {'pmid': '25208511',
              'doi': '10.1002/dta.1715',
              'title': 'Detection and in vitro metabolism of AOD9604',
              'authors': 'Cox HD et al.',
              'journal': 'Drug Test Anal',
              'year': '2015',
              'types': ['Journal Article', 'Research Support, N.I.H., Extramural', 'Validation Study']},
 '25278975': {'pmid': '25278975',
              'doi': '10.11909/j.issn.1671-5411.2014.03.007',
              'title': 'The cardiovascular action of hexarelin',
              'authors': 'Mao Y et al.',
              'journal': 'J Geriatr Cardiol',
              'year': '2014',
              'types': ['Journal Article', 'Review']},
 '30753815': {'pmid': '30753815',
              'doi': '10.1016/j.bcp.2019.02.008',
              'title': 'Small molecule nicotinamide N-methyltransferase inhibitor activates senescent muscle stem '
                       'cells and improves regenerative capacity of aged skeletal muscle',
              'authors': 'Neelakantan H et al.',
              'journal': 'Biochem Pharmacol',
              'year': '2019',
              'types': ['Journal Article', 'Research Support, N.I.H., Extramural', "Research Support, Non-U.S. Gov't"]},
 '31285507': {'pmid': '31285507',
              'doi': '10.1038/s41598-019-46178-9',
              'title': 'Inhibition of activin-like kinase 4/5 attenuates cancer cachexia associated muscle wasting',
              'authors': 'Levolger S et al.',
              'journal': 'Sci Rep',
              'year': '2019',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '34368359': {'pmid': '34368359',
              'doi': '10.1155/2021/9924314',
              'title': 'Roles of Nicotinamide N-Methyltransferase in Obesity and Type 2 Diabetes',
              'authors': 'Liu JR et al.',
              'journal': 'Biomed Res Int',
              'year': '2021',
              'types': ['Journal Article', 'Review']},
 '35013352': {'pmid': '35013352',
              'doi': '10.1038/s41598-021-03670-5',
              'title': 'Reduced calorie diet combined with NNMT inhibition establishes a distinct microbiome in DIO '
                       'mice',
              'authors': 'Dimet-Wiley A et al.',
              'journal': 'Sci Rep',
              'year': '2022',
              'types': ['Journal Article',
                        'Research Support, N.I.H., Extramural',
                        "Research Support, U.S. Gov't, Non-P.H.S."]},
 '35250870': {'pmid': '35250870',
              'doi': '10.3389/fendo.2022.812568',
              'title': 'Pubertal Timing and Growth Dynamics in Children With Severe Primary IGF-1 Deficiency: Results '
                       'From the European Increlex^®^ Growth Forum Database Registry',
              'authors': 'Bang P et al.',
              'journal': 'Front Endocrinol (Lausanne)',
              'year': '2022',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '38873418': {'pmid': '38873418',
              'doi': '10.3389/fphar.2024.1402138',
              'title': 'Growth hormone releasing peptide-6 (GHRP-6) prevents doxorubicin-induced myocardial and '
                       'extra-myocardial damages by activating prosurvival mechanisms',
              'authors': 'Berlanga-Acosta J et al.',
              'journal': 'Front Pharmacol',
              'year': '2024',
              'types': ['Journal Article']},
 '38958228': {'pmid': '38958228',
              'doi': '10.1515/jpem-2024-0115',
              'title': 'Robust growth hormone responses to GH-releasing peptide 2 in adolescents',
              'authors': 'Onuki T et al.',
              'journal': 'J Pediatr Endocrinol Metab',
              'year': '2024',
              'types': ['Journal Article']},
 '39161060': {'pmid': '39161060',
              'doi': '10.1111/dom.15879',
              'title': 'Nicotinamide N-methyltransferase inhibition mitigates obesity-related metabolic dysfunction',
              'authors': 'Babula JJ et al.',
              'journal': 'Diabetes Obes Metab',
              'year': '2024',
              'types': ['Journal Article', 'Research Support, N.I.H., Extramural', "Research Support, Non-U.S. Gov't"]},
 '39529965': {'pmid': '39529965',
              'doi': '10.3389/fped.2024.1461163',
              'title': 'Clinical characteristics and treatment efficacy in patients with primary severe IGF-1 '
                       'deficiency treated with recombinant IGF-1',
              'authors': 'Denaite D, Navardauskaite R',
              'journal': 'Front Pediatr',
              'year': '2024',
              'types': ['Journal Article']},
 '41966639': {'pmid': '41966639',
              'doi': '10.1007/s40279-026-02437-0',
              'title': 'Safety and Efficacy of Approved and Unapproved Peptide Therapies for Musculoskeletal Injuries '
                       'and Athletic Performance',
              'authors': 'Mendias CL, Awan TM',
              'journal': 'Sports Med',
              'year': '2026',
              'types': ['Journal Article', 'Review']},
 '6714155': {'pmid': '6714155',
             'doi': '10.1210/endo-114-5-1537',
             'title': 'On the in vitro and in vivo activity of a new synthetic hexapeptide that acts on the pituitary '
                      'to specifically release growth hormone',
             'authors': 'Bowers CY et al.',
             'journal': 'Endocrinology',
             'year': '1984',
             'types': ['Journal Article', "Research Support, Non-U.S. Gov't", "Research Support, U.S. Gov't, P.H.S."]},
 '7508487': {'pmid': '7508487',
             'doi': '10.1677/joe.0.1390259',
             'title': 'Effects of insulin-like growth factor-I and its analogues on bovine hydrogen peroxide release '
                      'by neutrophils and blastogenesis by mononuclear cells',
             'authors': 'Zhao X et al.',
             'journal': 'J Endocrinol',
             'year': '1993',
             'types': ['Comparative Study', 'Journal Article', "Research Support, Non-U.S. Gov't"]},
 '7957536': {'pmid': '7957536',
             'doi': '10.1007/BF00191904',
             'title': 'Growth hormone-releasing activity of hexarelin in humans. A dose-response study',
             'authors': 'Imbimbo BP et al.',
             'journal': 'Eur J Clin Pharmacol',
             'year': '1994',
             'types': ['Clinical Trial',
                       'Journal Article',
                       'Randomized Controlled Trial',
                       "Research Support, Non-U.S. Gov't"]},
 '8053901': {'pmid': '8053901',
             'doi': '10.1042/bj3010769',
             'title': 'Effects of insulin and insulin-like growth factors on protein and energy metabolism in '
                      'tumour-bearing rats',
             'authors': 'Tomas FM et al.',
             'journal': 'Biochem J',
             'year': '1994',
             'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '8329830': {'pmid': '8329830',
             'doi': '10.1111/j.1651-2227.1993.tb12834.x',
             'title': 'A comparative study of growth hormone (GH) and GH-releasing hormone(1-29)-NH2 for stimulation '
                      'of growth in children with GH deficiency',
             'authors': 'Chen RG et al.',
             'journal': 'Acta Paediatr Suppl',
             'year': '1993',
             'types': ['Clinical Trial', 'Comparative Study', 'Journal Article', 'Randomized Controlled Trial']},
 '8549937': {'pmid': '8549937',
             'doi': '10.1136/gut.37.5.630',
             'title': 'Administration of insulin-like growth factor-I (IGF-I) peptides for three days stimulates '
                      'proliferation of the small intestinal epithelium in rats',
             'authors': 'Steeb CB et al.',
             'journal': 'Gut',
             'year': '1995',
             'types': ['Journal Article']},
 '9005976': {'pmid': '9005976',
             'doi': '10.1016/s0026-0495(97)90174-8',
             'title': 'Effects of single nightly injections of growth hormone-releasing hormone (GHRH 1-29) in healthy '
                      'elderly men',
             'authors': 'Vittone J et al.',
             'journal': 'Metabolism',
             'year': '1997',
             'types': ['Clinical Trial',
                       'Journal Article',
                       "Research Support, Non-U.S. Gov't",
                       "Research Support, U.S. Gov't, P.H.S."]},
 '9467542': {'pmid': '9467542',
             'doi': '10.1210/jcem.83.2.4539',
             'title': 'Two-month treatment of obese subjects with the oral growth hormone (GH) secretagogue MK-677 '
                      'increases GH secretion, fat-free mass, and energy expenditure',
             'authors': 'Svensson J et al.',
             'journal': 'J Clin Endocrinol Metab',
             'year': '1998',
             'types': ['Clinical Trial',
                       'Journal Article',
                       'Randomized Controlled Trial',
                       "Research Support, Non-U.S. Gov't"]},
 '9543138': {'pmid': '9543138',
             'doi': '10.1210/jcem.83.4.4711',
             'title': 'Growth hormone (GH)-releasing peptide-6 requires endogenous hypothalamic GH-releasing hormone '
                      'for maximal GH stimulation',
             'authors': 'Pandya N et al.',
             'journal': 'J Clin Endocrinol Metab',
             'year': '1998',
             'types': ['Clinical Trial',
                       'Journal Article',
                       'Randomized Controlled Trial',
                       "Research Support, U.S. Gov't, Non-P.H.S.",
                       "Research Support, U.S. Gov't, P.H.S."]},
 '9589671': {'pmid': '9589671',
             'doi': '10.1210/jcem.83.5.4812',
             'title': 'Growth hormone status during long-term hexarelin therapy',
             'authors': 'Rahim A et al.',
             'journal': 'J Clin Endocrinol Metab',
             'year': '1998',
             'types': ['Clinical Trial', 'Journal Article', "Research Support, Non-U.S. Gov't"]}}

NEW_WEB_REFS = {'fda-geref-2013': {'title': 'Determination that GEREF (sermorelin acetate) injection was not withdrawn from sale for '
                             'reasons of safety or effectiveness (Federal Register notice)',
                    'source': 'U.S. Food and Drug Administration',
                    'year': '2013',
                    'url': 'https://www.govinfo.gov/content/pkg/FR-2013-03-04/html/2013-04827.htm'}}
