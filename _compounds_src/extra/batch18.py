NEW_COMPOUNDS = [{'slug': 'ky-19382',
  'name': 'KY19382',
  'aka': ['KY-19382', "5,6-dichloroindirubin-3'-methoxime"],
  'category': 'skin',
  'evidence': 'preclinical',
  'kind': 'Small molecule (not a peptide), indirubin derivative that activates Wnt/beta-catenin signaling',
  'status': 'Not approved for any human use; research compound only',
  'tagline': 'A Korean lab compound that regrew hair in mice by switching on Wnt signaling; it has never been tested '
             'in people.',
  'overview': ["KY19382 is 5,6-dichloroindirubin-3'-methoxime, a small molecule built from the indirubin family "
               '[[37511501]]. It was picked out from indirubin analogues that block the binding of the protein CXXC5 '
               'to Dishevelled, a step that normally holds back Wnt/beta-catenin signaling [[30971423]] [[33751552]].',
               'Wnt/beta-catenin signaling in the hair follicle, including the dermal papilla, is central to hair '
               'growth, which is why the compound has been studied for hair loss [[33751552]].',
               'Almost all published work comes from one Yonsei University group whose senior author is also '
               'affiliated with CK Biotech/CK Regeon, a company developing these molecules [[33751552]] [[40887499]]. '
               'We found no human studies.'],
  'mechanism': ['By interfering with CXXC5, a negative feedback regulator of the Wnt pathway, KY19382 raises '
                'beta-catenin levels in cells [[37511501]] [[33751552]].',
                'In human dermal papilla cells it raised markers of hair induction and cell growth (alkaline '
                'phosphatase and PCNA) [[33751552]]. In skin cells it increased migration of keratinocytes and '
                'fibroblasts along with collagen and keratin markers [[37511501]].'],
  'findings': ['In mice it induced hair regrowth, and it lengthened hairs in cultured mouse whiskers and human hair '
               'follicles. It also increased the formation of new hair follicles in wounded mouse skin [[33751552]].',
               'In diabetic mice, which showed delayed hair regrowth, it restored regrowth and new follicle formation, '
               'and it lengthened human hair follicles grown in high-glucose conditions [[36016500]]. Combining it '
               'with a PKM2 activator boosted hair regrowth further in mice [[36559274]].',
               'In mouse wound models it sped up skin healing [[37511501]], including in diabetic mice, where an '
               'independent Chinese group reported better blood-vessel growth and collagen [[40001144]]. In adolescent '
               'mice it lengthened the tibia by delaying growth-plate aging [[30971423]].'],
  'safety': ['There are no human safety data. Because Wnt/beta-catenin activation is a concern in cancer, the '
             'developers tested it in skin cancer models and reported that it suppressed rather than promoted tumor '
             'features there [[40887499]]; this has not been confirmed by other groups.',
             'Other labs have used it as a research tool to switch on Wnt signaling in cancer cell experiments, where '
             'Wnt activation supported cancer-cell growth [[40170083]] [[36460804]]. Its long-term effects in living '
             'animals and people are unknown.'],
  'related': ['ru58841', 'pyrilutamide', 'ghk-cu']},
 {'slug': 'empagliflozin',
  'name': 'Empagliflozin (Jardiance)',
  'aka': ['Jardiance', 'BI 10773'],
  'category': 'energy',
  'evidence': 'approved',
  'kind': 'Small molecule (not a peptide), SGLT2 inhibitor',
  'status': 'FDA-approved prescription drug (Jardiance) for type 2 diabetes, heart failure and chronic kidney disease',
  'tagline': 'A diabetes pill that makes the kidneys pass sugar into the urine; large trials showed fewer '
             'heart-failure and kidney events.',
  'overview': ['Empagliflozin is an oral inhibitor of sodium-glucose cotransporter 2 (SGLT2) [[26488032]]. Boehringer '
               "Ingelheim's Jardiance was first approved by the FDA in August 2014 and is sold by prescription "
               '[[b18-fda-jardiance]].',
               'Its label covers reducing cardiovascular death and heart-failure hospitalization in adults with heart '
               'failure, slowing kidney decline in chronic kidney disease, reducing cardiovascular death in type 2 '
               'diabetes with heart disease, and improving blood sugar in type 2 diabetes in adults and children 10 '
               'and older [[b18-fda-jardiance-label]].'],
  'mechanism': ['By blocking SGLT2 in the kidney, it reduces the reabsorption of filtered glucose so that more glucose '
                'leaves in the urine, which lowers blood sugar [[26488032]].',
                'In diabetes trials it was also linked to weight loss and modest drops in blood pressure, and it did '
                'not raise the risk of low blood sugar unless combined with insulin or drugs that release insulin '
                '[[26488032]].'],
  'findings': ['In EMPA-REG OUTCOME, 7,020 people with type 2 diabetes and heart disease had fewer combined '
               'cardiovascular deaths, heart attacks and strokes on empagliflozin than on placebo, mainly through '
               'lower cardiovascular death (38% relative reduction), along with fewer heart-failure hospitalizations '
               'and fewer deaths from any cause [[26378978]].',
               'In heart failure with reduced ejection fraction (EMPEROR-Reduced, 3,730 patients), it lowered the '
               'combined risk of cardiovascular death or heart-failure hospitalization by about a quarter, with or '
               'without diabetes [[32865377]]. In heart failure with preserved ejection fraction (EMPEROR-Preserved, '
               '5,988 patients), it also lowered that risk, mainly by reducing hospitalizations [[34449189]] '
               '[[36216487]].',
               'In EMPA-KIDNEY, 6,609 people with chronic kidney disease had a lower risk of kidney disease '
               'progression or cardiovascular death than on placebo, with or without diabetes [[36331190]].'],
  'safety': ['The label warns of ketoacidosis, volume depletion, urinary and genital infections including the rare '
             "Fournier's gangrene, low blood sugar when combined with insulin or insulin secretagogues, lower-limb "
             'amputation and allergic reactions. Urinary tract and female genital yeast infections are the most common '
             'side effects [[b18-fda-jardiance-label]].',
             'SGLT2 inhibitors can cause ketoacidosis with near-normal blood sugar (euglycemic DKA), which can be hard '
             'to recognize because the usual high glucose is missing [[37797963]]. In EMPEROR-Preserved, genital and '
             'urinary infections and low blood pressure were reported more often than with placebo [[34449189]].'],
  'related': ['metformin', 'semaglutide', 'tirzepatide']},
 {'slug': 'berberine',
  'name': 'Berberine',
  'aka': ['Berberine chloride', 'Berberine hydrochloride'],
  'category': 'energy',
  'evidence': 'trials',
  'kind': 'Plant alkaloid (isoquinoline, not a peptide)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'A plant alkaloid that lowered blood sugar and cholesterol in many small trials of mixed quality.',
  'overview': ['Berberine is the main active compound of Rhizoma Coptidis (goldthread), an herb long used in '
               'traditional Chinese formulas for diabetes [[34956436]]. It is widely used as a plant extract in '
               'clinical practice [[36999891]].',
               'In the US it is sold as a dietary supplement, and the FDA does not approve dietary supplements before '
               'they are marketed [[b18-fda-dsqa]].'],
  'mechanism': ["In human liver cells and hamsters it raised LDL receptor levels by stabilizing the receptor's mRNA, a "
                'cholesterol-lowering route different from statins [[15531889]].',
                'Like metformin, it inhibits complex I of the mitochondrial respiratory chain, and complex I '
                'inhibition improved glucose handling in cells and mice even when AMPK was blocked [[29106036]].'],
  'findings': ['A meta-analysis of 46 randomized trials in type 2 diabetes found lower HbA1c, fasting and after-meal '
               'glucose, insulin resistance and blood lipids, most clearly when berberine was added to standard '
               'treatment [[34956436]]. A 2024 meta-analysis of 50 trials (4,150 participants) reached similar '
               'conclusions [[39640489]].',
               'A meta-analysis in adults found reductions in triglycerides, total and LDL cholesterol, fasting '
               'glucose, HbA1c, systolic blood pressure and body weight, though the weight change was under 1 kg '
               '[[36313096]].',
               'An umbrella review graded the evidence and said the methods of published meta-analyses need to improve '
               'and that results should be confirmed in high-quality trials [[36999891]]. The diabetes meta-analysis '
               'drew on four Chinese-language databases as well as English ones [[34956436]].'],
  'safety': ['Gastrointestinal effects such as constipation and diarrhea are the most common side effects '
             '[[36999891]].',
             'In healthy volunteers it raised blood levels of the transplant drug cyclosporine, possibly by inhibiting '
             'the liver and gut enzyme CYP3A4, which points to a risk of drug interactions [[16541194]].'],
  'related': ['metformin', 'empagliflozin', 'nad']},
 {'slug': 'creatine',
  'name': 'Creatine monohydrate',
  'aka': ['Creatine'],
  'category': 'energy',
  'evidence': 'trials',
  'kind': 'Naturally occurring amino-acid derivative (not a peptide)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'One of the best-studied sports supplements; it modestly adds strength and lean mass with training, while '
             'brain benefits are less certain.',
  'overview': ['Creatine is one of the most popular nutritional aids used by athletes, and supplementing raises '
               'creatine stores inside muscle [[28615996]].',
               'It is sold as a dietary supplement, which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]].'],
  'mechanism': ['Higher muscle creatine is thought to explain the improvements seen in short, high-intensity exercise, '
                'which can in turn support greater training adaptations [[28615996]].',
                'Creatine also plays a role in brain energy metabolism, and supplementing may raise brain creatine '
                'stores, which is the rationale for studying it for memory [[35984306]].'],
  'findings': ['In a meta-analysis of 22 trials in older adults doing resistance training, creatine added about 1.4 kg '
               'more lean tissue and more chest and leg press strength than placebo [[29138605]]. In healthy adults, a '
               'meta-analysis of imaging studies found only a very small added effect on muscle size [[37432300]].',
               'A meta-analysis of 8 trials found improved memory scores with creatine overall, with the effect seen '
               'in older adults but not in younger ones [[35984306]].',
               'In 2024 the European Food Safety Authority reviewed the evidence and concluded that a cause-and-effect '
               'link between creatine and better cognitive function had not been established [[39564533]].'],
  'safety': ['The International Society of Sports Nutrition position stand describes short- and long-term use as safe '
             'and well tolerated in healthy people and several patient groups [[28615996]]. Several of its authors '
             'list affiliations with supplement or nutrition companies [[28615996]].',
             'A 2025 meta-analysis found a small rise in blood creatinine with creatine, likely from creatine turnover '
             'rather than kidney damage, and no significant change in measured kidney filtration [[41199218]]. A '
             'higher creatinine reading can therefore be misread as a kidney problem.'],
  'related': ['l-carnitine', 'alpha-gpc', 'nad']},
 {'slug': 'ashwagandha',
  'name': 'Ashwagandha (Withania somnifera extract)',
  'aka': ['Withania somnifera', 'Indian ginseng', 'Winter cherry'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Herbal root or leaf extract (not a single compound)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'An Ayurvedic herb that lowered stress scores in small trials; rare cases of serious liver injury have '
             'been reported.',
  'overview': ['Ashwagandha (Withania somnifera) is an herb from Indian Ayurvedic medicine, and several supplements '
               'containing it are sold in the US and Europe [[31991029]]. It is described as an adaptogen, a plant '
               'used to help the body cope with stress [[39348746]].',
               'It is sold as a dietary supplement, which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]]. Extracts vary in plant part and preparation, so results from one product may not '
               'apply to another.'],
  'mechanism': ['How ashwagandha might reduce stress is not well established. Trials measured lower blood cortisol, a '
                'stress hormone, compared with placebo [[39348746]].'],
  'findings': ['A meta-analysis of 9 randomized trials (558 people) found lower Perceived Stress Scale and Hamilton '
               'Anxiety scores and lower cortisol with ashwagandha than with placebo [[39348746]].',
               'A Bayesian meta-analysis of 12 trials in healthy people found it more effective than placebo for '
               'strength, aerobic fitness and recovery measures, but said more comparable studies are needed '
               '[[33670194]].',
               'The trials were small, and the meta-analysis authors said more information is needed on long-term '
               'safety [[39348746]].'],
  'safety': ['Cases from Iceland and the US Drug-Induced Liver Injury Network described jaundice and prolonged itching '
             'after 2 to 12 weeks of use. The injury was cholestatic or mixed, and liver tests returned to normal '
             'within 1 to 5 months [[31991029]].',
             'A case series from India described liver injury from single-ingredient products. Three patients with '
             'pre-existing liver disease developed acute-on-chronic liver failure and died, and testing of the '
             'products found no contamination [[37756041]].'],
  'related': ['rhodiola', 'l-theanine', 'apigenin']},
 {'slug': 'apigenin',
  'name': 'Apigenin',
  'aka': ["4',5,7-Trihydroxyflavone"],
  'category': 'nootropic',
  'evidence': 'preclinical',
  'kind': 'Plant flavonoid (not a peptide)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'A chamomile flavonoid that blocks the NAD-consuming enzyme CD38 in mice; no trials of apigenin itself in '
             'people.',
  'overview': ["Apigenin (5,7,4'-trihydroxyflavone) is a flavonoid found in chamomile flowers (Matricaria recutita), "
               'which are used in folk medicine as a calming tea [[7617761]].',
               'It is sold as a dietary supplement, which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]]. We found no published randomized trials of apigenin on its own in people.'],
  'mechanism': ['Apigenin inhibits CD38, the main enzyme that breaks down NAD+ in mammals. In cells this raised NAD+ '
                'levels, and in obese mice it raised NAD+ and improved glucose and fat metabolism [[23172919]].',
                'It binds the benzodiazepine site in the brain. In mice it reduced anxiety-like behavior without '
                'sedation, while much larger amounts caused mild sedation [[7617761]].'],
  'findings': ['In diabetic rats it reduced kidney damage, lowered CD38 and restored the NAD+/NADH ratio and Sirt3 '
               'activity in kidney cells [[32507768]].',
               'A review of cancer research found many cell and animal studies and a few cohort studies, and said '
               'clinical studies are needed [[33333052]].',
               'About chamomile extract (not apigenin alone): in a small 8-week trial of 57 people with mild to '
               'moderate generalized anxiety, it lowered anxiety scores slightly more than placebo [[19593179]].'],
  'safety': ['A review described apigenin as safe and noted efforts, such as nanoparticle forms, to improve its poor '
             'bioavailability [[33333052]]. Without human trials of apigenin itself, its safety as a supplement is not '
             'well defined.',
             'In the chamomile extract trial, side effects were similar to placebo [[19593179]].'],
  'related': ['nad', 'nicotinamide-riboside', 'l-theanine']},
 {'slug': 'lions-mane',
  'name': "Lion's Mane (Hericium erinaceus)",
  'aka': ['Hericium erinaceus', 'Yamabushitake'],
  'category': 'nootropic',
  'evidence': 'limited',
  'kind': 'Edible mushroom extract or powder (not a single compound)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'An edible mushroom with nerve-growth effects in lab studies; only a couple of very small human trials.',
  'overview': ["Lion's Mane (Hericium erinaceus) is an edible mushroom used in traditional medicine in Asia and Europe "
               '[[38141002]]. Its studied compounds include erinacines and hericenones [[37958943]].',
               'It is sold as a dietary supplement, which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]]. Reviewers have called for better standardization of these supplements [[37958943]].'],
  'mechanism': ['In cell and animal studies it stimulated release of nerve growth factor, reduced inflammation and '
                'oxidative stress, and protected nerve cells from programmed cell death [[37958943]].'],
  'findings': ['In a double-blind trial of 30 Japanese adults aged 50 to 80 with mild cognitive impairment, cognitive '
               'scores rose more on the mushroom powder than on placebo over 16 weeks, then fell again 4 weeks after '
               'stopping [[18844328]]. This small finding has not been replicated [[38141002]].',
               'In a pilot trial of 41 healthy young adults, a single serving improved speed on one attention task, '
               'and 28 days of use showed only a trend toward lower stress, alongside some null and negative results '
               '[[38004235]].'],
  'safety': ['It appears safe as powder or capsules, but one case of anaphylaxis after eating the fresh mushroom has '
             'been reported [[38141002]].'],
  'related': ['citicoline', 'alpha-gpc', 'huperzine-a']},
 {'slug': 'huperzine-a',
  'name': 'Huperzine A',
  'aka': ['Selagine', '(-)-Huperzine A'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Plant alkaloid (not a peptide), acetylcholinesterase inhibitor',
  'status': 'Not FDA-approved; sold in the US as a dietary supplement',
  'tagline': 'A club-moss alkaloid that blocks acetylcholine breakdown like dementia drugs; Chinese trials look '
             'positive, but a US trial missed its main goal.',
  'overview': ['Huperzine A is a natural cholinesterase inhibitor taken from the Chinese club moss Huperzia serrata, '
               "and it has been compared with the cholinesterase inhibitors used for Alzheimer's disease [[21502597]] "
               '[[24086396]].',
               'In the US it is sold as a dietary supplement, which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]].'],
  'mechanism': ['It is a reversible, competitive inhibitor of acetylcholinesterase, the enzyme that breaks down the '
                'messenger acetylcholine, and lab studies report protection of cells against several toxic insults '
                '[[18425924]].'],
  'findings': ['A meta-analysis of 20 trials (1,823 people) found better cognitive scores, daily-living function and '
               "global ratings in Alzheimer's disease, but most trials had a high risk of bias, so the authors urged "
               'caution [[24086396]]. A Cochrane review of 6 trials reached a similar view [[18425924]].',
               "In a US multicenter phase II trial of 210 people with mild to moderate Alzheimer's disease, the "
               'primary analysis showed no cognitive benefit at the lower tested exposure. A higher exposure improved '
               'one cognitive scale in secondary analyses, but not global or daily-living measures [[21502597]].'],
  'safety': ['In the trials reviewed, side effects were mild and did not differ significantly from control groups, and '
             'no trial reported severe adverse events [[18425924]] [[24086396]].',
             'Most trial data come from short studies, many of low quality, so long-term safety is not well '
             'established [[24086396]].'],
  'related': ['donepezil', 'alpha-gpc', 'citicoline']},
 {'slug': 'ergothioneine',
  'name': 'L-Ergothioneine',
  'aka': ['Ergothioneine', 'EGT'],
  'category': 'energy',
  'evidence': 'limited',
  'kind': 'Naturally occurring amino-acid derivative of histidine (not a peptide)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'A mushroom-derived antioxidant that the body has its own transporter for; linked to lower mortality in '
             'one cohort, but human trials are tiny.',
  'overview': ['Ergothioneine is a histidine-derived compound found in many foods and in high amounts in mushrooms '
               '[[34715934]]. People get all of it from food [[15795384]].',
               'It is sold as a dietary supplement [[34715934]], which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]]. The European Food Safety Authority concluded that synthetic L-ergothioneine is safe '
               'as a novel food at its proposed uses [[32625352]].'],
  'mechanism': ['The transporter OCTN1 (SLC22A4) moves ergothioneine into cells far more efficiently than other '
                'substances, so researchers proposed calling it the ergothioneine transporter. Cells that have it '
                'accumulate and hold on to ergothioneine [[15795384]] [[18670092]].',
                'Inside cells it acts as an antioxidant [[34715934]]. The exact purpose of its accumulation is still '
                'unresolved [[15795384]].'],
  'findings': ['In a Swedish population cohort of 3,236 people followed for about 21 years, higher blood ergothioneine '
               'was linked to lower risk of coronary disease, cardiovascular death and death from any cause '
               '[[31672783]]. This is an observational link and does not prove cause and effect.',
               'In a pilot trial of 19 older adults with mild cognitive impairment, a year of ergothioneine was '
               'associated with better scores on one learning test and stable levels of a nerve-damage marker compared '
               'with placebo [[39544014]].',
               'In a 12-week trial of 80 healthy women, an ergothioneine-rich mushroom raised blood ergothioneine and '
               'improved some skin moisture and wrinkle scores compared with placebo [[38887673]].'],
  'safety': ['In the year-long pilot trial, blood counts and kidney and liver tests did not change [[39544014]]. EFSA '
             'extended its safety conclusion to infants, young children and pregnant and breastfeeding women at the '
             'proposed use levels [[32625352]].',
             'As of 2021, researchers noted that no intervention trials of its health benefits in people had been '
             'published, and the trials since then are small, so long-term effects of supplementing are not well known '
             '[[34715934]] [[39544014]].'],
  'related': ['glutathione', 'nad', 'coq10']},
 {'slug': 'coq10',
  'name': 'Coenzyme Q10 (ubiquinone/ubiquinol)',
  'aka': ['CoQ10', 'Ubiquinone', 'Ubiquinol', 'Ubidecarenone'],
  'category': 'energy',
  'evidence': 'trials',
  'kind': 'Fat-soluble, redox-active lipid made by the body (not a peptide)',
  'status': 'Not an FDA-approved drug; sold in the US as a dietary supplement',
  'tagline': 'The electron carrier of the mitochondria; one heart-failure trial looked promising, while a large '
             "Parkinson's trial showed no benefit.",
  'overview': ['Coenzyme Q is a very fat-soluble, redox-active lipid best known for carrying electrons between '
               'complexes of the mitochondrial respiratory chain [[36702698]].',
               'It is sold as a dietary supplement [[9621803]], which the FDA does not approve before it is marketed '
               '[[b18-fda-dsqa]].'],
  'mechanism': ['Beyond energy production, CoQ feeds electrons from many pathways into the respiratory chain, serves '
                'as a cofactor in other reactions, detoxifies damaging lipids and takes part in cell signaling '
                '[[36702698]].',
                'Low heart-muscle CoQ10 has been linked to more severe heart failure [[25282031]].'],
  'findings': ['In Q-SYMBIO, 420 patients with moderate to severe heart failure had no short-term changes at 16 weeks, '
               'but over 2 years major cardiovascular events (15% vs 26%) and deaths were lower with CoQ10 than '
               'placebo [[25282031]]. It was a single, relatively small trial [[25282031]].',
               "In a phase III trial of 600 people with early Parkinson's disease, CoQ10 was well tolerated but showed "
               'no benefit, and the trial was stopped for futility [[24664227]].',
               'A meta-analysis of 12 trials (575 patients) found less statin-related muscle pain, weakness and cramps '
               'with CoQ10, without a change in creatine kinase [[30371340]]. In the mitochondrial disease MELAS it is '
               'commonly used without proven efficacy [[26095523]].'],
  'safety': ["It was safe and well tolerated in the Parkinson's and heart-failure trials [[24664227]] [[25282031]].",
             'It is chemically similar to vitamin K, and a case report described reduced response to the blood thinner '
             'warfarin while taking it [[9621803]].'],
  'related': ['idebenone', 'ss-31', 'l-carnitine']}]

NEW_REFS = {'15531889': {'pmid': '15531889',
              'doi': '10.1038/nm1135',
              'title': 'Berberine is a novel cholesterol-lowering drug working through a unique mechanism distinct '
                       'from statins',
              'authors': 'Kong W et al.',
              'journal': 'Nat Med',
              'year': '2004',
              'types': ['Clinical Trial', 'Comparative Study', 'Journal Article']},
 '15795384': {'pmid': '15795384',
              'doi': '10.1073/pnas.0408624102',
              'title': 'Discovery of the ergothioneine transporter',
              'authors': 'Gründemann D et al.',
              'journal': 'Proc Natl Acad Sci U S A',
              'year': '2005',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '16541194': {'pmid': '16541194',
              'doi': '10.1358/mf.2006.28.1.962774',
              'title': 'The effects of berberine on the pharmacokinetics of cyclosporin A in healthy volunteers',
              'authors': 'Xin HW et al.',
              'journal': 'Methods Find Exp Clin Pharmacol',
              'year': '2006',
              'types': ['Clinical Trial', 'Comparative Study', 'Journal Article']},
 '18425924': {'pmid': '18425924',
              'doi': '10.1002/14651858.CD005592.pub2',
              'title': "Huperzine A for Alzheimer's disease",
              'authors': 'Li J et al.',
              'journal': 'Cochrane Database Syst Rev',
              'year': '2008',
              'types': ['Journal Article', 'Meta-Analysis', 'Systematic Review']},
 '18670092': {'pmid': '18670092',
              'doi': '10.1248/bpb.31.1580',
              'title': 'Functional characterization of ergothioneine transport by rat organic cation/carnitine '
                       'transporter Octn1 (slc22a4)',
              'authors': 'Nakamura T et al.',
              'journal': 'Biol Pharm Bull',
              'year': '2008',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '18844328': {'pmid': '18844328',
              'doi': '10.1002/ptr.2634',
              'title': 'Improving effects of the mushroom Yamabushitake (Hericium erinaceus) on mild cognitive '
                       'impairment: a double-blind placebo-controlled clinical trial',
              'authors': 'Mori K et al.',
              'journal': 'Phytother Res',
              'year': '2009',
              'types': ['Journal Article', 'Randomized Controlled Trial']},
 '19593179': {'pmid': '19593179',
              'doi': '10.1097/JCP.0b013e3181ac935c',
              'title': 'A randomized, double-blind, placebo-controlled trial of oral Matricaria recutita (chamomile) '
                       'extract therapy for generalized anxiety disorder',
              'authors': 'Amsterdam JD et al.',
              'journal': 'J Clin Psychopharmacol',
              'year': '2009',
              'types': ['Journal Article', 'Randomized Controlled Trial', 'Research Support, N.I.H., Extramural']},
 '21502597': {'pmid': '21502597',
              'doi': '10.1212/WNL.0b013e318216eb7b',
              'title': 'A phase II trial of huperzine A in mild to moderate Alzheimer disease',
              'authors': 'Rafii MS et al.',
              'journal': 'Neurology',
              'year': '2011',
              'types': ['Clinical Trial, Phase II',
                        'Journal Article',
                        'Randomized Controlled Trial',
                        'Research Support, N.I.H., Extramural',
                        "Research Support, Non-U.S. Gov't"]},
 '23172919': {'pmid': '23172919',
              'doi': '10.2337/db12-1139',
              'title': 'Flavonoid apigenin is an inhibitor of the NAD+ ase CD38: implications for cellular NAD+ '
                       'metabolism, protein acetylation, and treatment of metabolic syndrome',
              'authors': 'Escande C et al.',
              'journal': 'Diabetes',
              'year': '2013',
              'types': ['Journal Article']},
 '24086396': {'pmid': '24086396',
              'doi': '10.1371/journal.pone.0074916',
              'title': "Huperzine A for Alzheimer's disease: a systematic review and meta-analysis of randomized "
                       'clinical trials',
              'authors': 'Yang G et al.',
              'journal': 'PLoS One',
              'year': '2013',
              'types': ['Journal Article', 'Meta-Analysis', "Research Support, Non-U.S. Gov't", 'Systematic Review']},
 '24664227': {'pmid': '24664227',
              'doi': '10.1001/jamaneurol.2014.131',
              'title': 'A randomized clinical trial of high-dosage coenzyme Q10 in early Parkinson disease: no '
                       'evidence of benefit',
              'authors': 'Parkinson Study Group QE3 Investigators et al.',
              'journal': 'JAMA Neurol',
              'year': '2014',
              'types': ['Clinical Trial, Phase III',
                        'Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial']},
 '25282031': {'pmid': '25282031',
              'doi': '10.1016/j.jchf.2014.06.008',
              'title': 'The effect of coenzyme Q10 on morbidity and mortality in chronic heart failure: results from '
                       'Q-SYMBIO: a randomized double-blind trial',
              'authors': 'Mortensen SA et al.',
              'journal': 'JACC Heart Fail',
              'year': '2014',
              'types': ['Clinical Trial, Phase II',
                        'Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial']},
 '26095523': {'pmid': '26095523',
              'doi': '10.1016/j.ymgme.2015.06.004',
              'title': 'MELAS syndrome: Clinical manifestations, pathogenesis, and treatment options',
              'authors': 'El-Hattab AW et al.',
              'journal': 'Mol Genet Metab',
              'year': '2015',
              'types': ['Journal Article', 'Review']},
 '26378978': {'pmid': '26378978',
              'doi': '10.1056/NEJMoa1504720',
              'title': 'Empagliflozin, Cardiovascular Outcomes, and Mortality in Type 2 Diabetes',
              'authors': 'Zinman B et al.',
              'journal': 'N Engl J Med',
              'year': '2015',
              'types': ['Comparative Study',
                        'Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial',
                        "Research Support, Non-U.S. Gov't"]},
 '26488032': {'pmid': '26488032',
              'doi': '10.1358/dot.2015.51.9.2368554',
              'title': 'Empagliflozin: a new treatment option for patients with type 2 diabetes mellitus',
              'authors': 'Dailey GE',
              'journal': 'Drugs Today (Barc)',
              'year': '2015',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't", 'Review']},
 '28615996': {'pmid': '28615996',
              'doi': '10.1186/s12970-017-0173-z',
              'title': 'International Society of Sports Nutrition position stand: safety and efficacy of creatine '
                       'supplementation in exercise, sport, and medicine',
              'authors': 'Kreider RB et al.',
              'journal': 'J Int Soc Sports Nutr',
              'year': '2017',
              'types': ['Journal Article', 'Review']},
 '29106036': {'pmid': '29106036',
              'doi': '10.1111/jcmm.13432',
              'title': 'Inhibition of mitochondrial complex I improves glucose metabolism independently of AMPK '
                       'activation',
              'authors': 'Hou WL et al.',
              'journal': 'J Cell Mol Med',
              'year': '2018',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '29138605': {'pmid': '29138605',
              'doi': '10.2147/OAJSM.S123529',
              'title': 'Effect of creatine supplementation during resistance training on lean tissue mass and muscular '
                       'strength in older adults: a meta-analysis',
              'authors': 'Chilibeck PD et al.',
              'journal': 'Open Access J Sports Med',
              'year': '2017',
              'types': ['Journal Article', 'Review']},
 '30371340': {'pmid': '30371340',
              'doi': '10.1161/JAHA.118.009835',
              'title': 'Effects of Coenzyme Q10 on Statin-Induced Myopathy: An Updated Meta-Analysis of Randomized '
                       'Controlled Trials',
              'authors': 'Qu H et al.',
              'journal': 'J Am Heart Assoc',
              'year': '2018',
              'types': ['Journal Article', 'Meta-Analysis', 'Review']},
 '30971423': {'pmid': '30971423',
              'doi': '10.26508/lsa.201800254',
              'title': 'CXXC5 mediates growth plate senescence and is a target for enhancement of longitudinal bone '
                       'growth',
              'authors': 'Choi S et al.',
              'journal': 'Life Sci Alliance',
              'year': '2019',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '31672783': {'pmid': '31672783',
              'doi': '10.1136/heartjnl-2019-315485',
              'title': 'Ergothioneine is associated with reduced mortality and decreased risk of cardiovascular '
                       'disease',
              'authors': 'Smith E et al.',
              'journal': 'Heart',
              'year': '2020',
              'types': ['Journal Article', 'Multicenter Study', "Research Support, Non-U.S. Gov't"]},
 '31991029': {'pmid': '31991029',
              'doi': '10.1111/liv.14393',
              'title': 'Ashwagandha-induced liver injury: A case series from Iceland and the US Drug-Induced Liver '
                       'Injury Network',
              'authors': 'Björnsson HK et al.',
              'journal': 'Liver Int',
              'year': '2020',
              'types': ['Journal Article',
                        'Research Support, N.I.H., Extramural',
                        'Research Support, N.I.H., Intramural']},
 '32507768': {'pmid': '32507768',
              'doi': '10.18632/aging.103410',
              'title': 'CD38 inhibition by apigenin ameliorates mitochondrial oxidative stress through restoration of '
                       'the intracellular NAD^+^/NADH ratio and Sirt3 activity in renal tubular cells in diabetic rats',
              'authors': 'Ogura Y et al.',
              'journal': 'Aging (Albany NY)',
              'year': '2020',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '32625352': {'pmid': '32625352',
              'doi': '10.2903/j.efsa.2017.5060',
              'title': 'Statement on the safety of synthetic l-ergothioneine as a novel food - supplementary dietary '
                       'exposure and safety assessment for infants and young children, pregnant and breastfeeding '
                       'women',
              'authors': 'EFSA Panel on Dietetic Products, Nutrition and Allergies (NDA) et al.',
              'journal': 'EFSA J',
              'year': '2017',
              'types': ['Journal Article']},
 '32865377': {'pmid': '32865377',
              'doi': '10.1056/NEJMoa2022190',
              'title': 'Cardiovascular and Renal Outcomes with Empagliflozin in Heart Failure',
              'authors': 'Packer M et al.',
              'journal': 'N Engl J Med',
              'year': '2020',
              'types': ['Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial',
                        "Research Support, Non-U.S. Gov't"]},
 '33333052': {'pmid': '33333052',
              'doi': '10.1016/j.lfs.2020.118814',
              'title': 'Rationalizing the therapeutic potential of apigenin against cancer',
              'authors': 'Ahmed SA et al.',
              'journal': 'Life Sci',
              'year': '2021',
              'types': ['Journal Article', 'Review']},
 '33670194': {'pmid': '33670194',
              'doi': '10.3390/jfmk6010020',
              'title': 'Effects of Ashwagandha (Withania somnifera) on Physical Performance: Systematic Review and '
                       'Bayesian Meta-Analysis',
              'authors': 'Bonilla DA et al.',
              'journal': 'J Funct Morphol Kinesiol',
              'year': '2021',
              'types': ['Journal Article', 'Review']},
 '33751552': {'pmid': '33751552',
              'doi': '10.1111/bph.15438',
              'title': 'KY19382, a novel activator of Wnt/β-catenin signalling, promotes hair regrowth and hair '
                       'follicle neogenesis',
              'authors': 'Ryu YC et al.',
              'journal': 'Br J Pharmacol',
              'year': '2021',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '34449189': {'pmid': '34449189',
              'doi': '10.1056/NEJMoa2107038',
              'title': 'Empagliflozin in Heart Failure with a Preserved Ejection Fraction',
              'authors': 'Anker SD et al.',
              'journal': 'N Engl J Med',
              'year': '2021',
              'types': ['Journal Article',
                        'Multicenter Study',
                        'Randomized Controlled Trial',
                        "Research Support, Non-U.S. Gov't"]},
 '34715934': {'pmid': '34715934',
              'doi': '10.1186/s40814-021-00929-6',
              'title': 'Ergothioneine supplementation in people with metabolic syndrome (ErgMS): protocol for a '
                       'randomised, double-blind, placebo-controlled pilot study',
              'authors': 'Tian X et al.',
              'journal': 'Pilot Feasibility Stud',
              'year': '2021',
              'types': ['Journal Article']},
 '34956436': {'pmid': '34956436',
              'doi': '10.1155/2021/2074610',
              'title': 'The Effect of Berberine on Metabolic Profiles in Type 2 Diabetic Patients: A Systematic Review '
                       'and Meta-Analysis of Randomized Controlled Trials',
              'authors': 'Guo J et al.',
              'journal': 'Oxid Med Cell Longev',
              'year': '2021',
              'types': ['Journal Article', 'Meta-Analysis', 'Systematic Review']},
 '35984306': {'pmid': '35984306',
              'doi': '10.1093/nutrit/nuac064',
              'title': 'Effects of creatine supplementation on memory in healthy individuals: a systematic review and '
                       'meta-analysis of randomized controlled trials',
              'authors': 'Prokopidis K et al.',
              'journal': 'Nutr Rev',
              'year': '2023',
              'types': ['Meta-Analysis', 'Systematic Review', 'Journal Article']},
 '36016500': {'pmid': '36016500',
              'doi': '10.5483/BMBRep.2022.55.11.081',
              'title': 'Wnt/β-catenin signaling activator restores hair regeneration suppressed by diabetes mellitus',
              'authors': 'Ryu YC et al.',
              'journal': 'BMB Rep',
              'year': '2022',
              'types': ['News']},
 '36216487': {'pmid': '36216487',
              'doi': '10.1016/j.hfc.2022.03.010',
              'title': 'SGLT2 Inhibitors and Heart Failure with Preserved Ejection Fraction',
              'authors': 'Jhund PS',
              'journal': 'Heart Fail Clin',
              'year': '2022',
              'types': ['Journal Article', 'Review']},
 '36313096': {'pmid': '36313096',
              'doi': '10.3389/fnut.2022.1013055',
              'title': 'The effects of berberine supplementation on cardiovascular risk factors in adults: A '
                       'systematic review and dose-response meta-analysis',
              'authors': 'Zamani M et al.',
              'journal': 'Front Nutr',
              'year': '2022',
              'types': ['Systematic Review', 'Journal Article']},
 '36331190': {'pmid': '36331190',
              'doi': '10.1056/NEJMoa2204233',
              'title': 'Empagliflozin in Patients with Chronic Kidney Disease',
              'authors': 'EMPA-KIDNEY Collaborative Group',
              'journal': 'N Engl J Med',
              'year': '2023',
              'types': ['Randomized Controlled Trial', 'Journal Article', "Research Support, Non-U.S. Gov't"]},
 '36460804': {'pmid': '36460804',
              'doi': '10.1038/s41417-022-00568-w',
              'title': 'STMN2 overexpression promotes cell proliferation and EMT in pancreatic cancer mediated by '
                       'WNT/β-catenin signaling',
              'authors': 'Shao M et al.',
              'journal': 'Cancer Gene Ther',
              'year': '2023',
              'types': ['Journal Article']},
 '36559274': {'pmid': '36559274',
              'doi': '10.3390/pharmaceutics14122774',
              'title': 'Pyruvate Kinase M2 Promotes Hair Regeneration by Connecting Metabolic and Wnt/β-Catenin '
                       'Signaling',
              'authors': 'Ryu YC et al.',
              'journal': 'Pharmaceutics',
              'year': '2022',
              'types': ['Journal Article']},
 '36702698': {'pmid': '36702698',
              'doi': '10.1016/j.tibs.2022.12.006',
              'title': 'Coenzyme Q biochemistry and biosynthesis',
              'authors': 'Guerra RM, Pagliarini DJ',
              'journal': 'Trends Biochem Sci',
              'year': '2023',
              'types': ['Journal Article', 'Review']},
 '36999891': {'pmid': '36999891',
              'doi': '10.1002/ptr.7806',
              'title': 'Berberine and health outcomes: An umbrella review',
              'authors': 'Li Z et al.',
              'journal': 'Phytother Res',
              'year': '2023',
              'types': ['Journal Article', 'Systematic Review']},
 '37432300': {'pmid': '37432300',
              'doi': '10.3390/nu15092116',
              'title': 'The Effects of Creatine Supplementation Combined with Resistance Training on Regional Measures '
                       'of Muscle Hypertrophy: A Systematic Review with Meta-Analysis',
              'authors': 'Burke R et al.',
              'journal': 'Nutrients',
              'year': '2023',
              'types': ['Meta-Analysis', 'Systematic Review', 'Journal Article']},
 '37511501': {'pmid': '37511501',
              'doi': '10.3390/ijms241411742',
              'title': 'KY19382 Accelerates Cutaneous Wound Healing via Activation of the Wnt/β-Catenin Signaling '
                       'Pathway',
              'authors': 'Yoon M et al.',
              'journal': 'Int J Mol Sci',
              'year': '2023',
              'types': ['Journal Article']},
 '37756041': {'pmid': '37756041',
              'doi': '10.1097/HC9.0000000000000270',
              'title': 'Ashwagandha-induced liver injury-A case series from India and literature review',
              'authors': 'Philips CA et al.',
              'journal': 'Hepatol Commun',
              'year': '2023',
              'types': ['Review', 'Journal Article']},
 '37797963': {'pmid': '37797963',
              'doi': '10.1136/bmjdrc-2023-003666',
              'title': 'Euglycemic diabetic ketoacidosis in the era of SGLT-2 inhibitors',
              'authors': 'Chow E et al.',
              'journal': 'BMJ Open Diabetes Res Care',
              'year': '2023',
              'types': ['Journal Article', 'Review']},
 '37958943': {'pmid': '37958943',
              'doi': '10.3390/ijms242115960',
              'title': 'Neurotrophic and Neuroprotective Effects of Hericium erinaceus',
              'authors': 'Szućko-Kociuba I et al.',
              'journal': 'Int J Mol Sci',
              'year': '2023',
              'types': ['Journal Article', 'Review']},
 '38004235': {'pmid': '38004235',
              'doi': '10.3390/nu15224842',
              'title': "The Acute and Chronic Effects of Lion's Mane Mushroom Supplementation on Cognitive Function, "
                       'Stress and Mood in Young Adults: A Double-Blind, Parallel Groups, Pilot Study',
              'authors': 'Docherty S et al.',
              'journal': 'Nutrients',
              'year': '2023',
              'types': ['Randomized Controlled Trial', 'Journal Article']},
 '38141002': {'pmid': '38141002',
              'doi': '10.1080/21678421.2023.2296557',
              'title': "ALSUntangled #73: Lion's Mane",
              'authors': 'Muhanna M et al.',
              'journal': 'Amyotroph Lateral Scler Frontotemporal Degener',
              'year': '2024',
              'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '38887673': {'pmid': '38887673',
              'doi': '10.3389/fmed.2024.1396783',
              'title': 'Effects of an ergothioneine-rich Pleurotus sp. on skin moisturizing functions and facial '
                       'conditions: a randomized, double-blind, placebo-controlled trial',
              'authors': 'Hanayama M et al.',
              'journal': 'Front Med (Lausanne)',
              'year': '2024',
              'types': ['Journal Article']},
 '39348746': {'pmid': '39348746',
              'doi': '10.1016/j.explore.2024.103062',
              'title': 'Effects of Ashwagandha (Withania Somnifera) on stress and anxiety: A systematic review and '
                       'meta-analysis',
              'authors': 'Arumugam V et al.',
              'journal': 'Explore (NY)',
              'year': '2024',
              'types': ['Systematic Review', 'Journal Article', 'Meta-Analysis']},
 '39544014': {'pmid': '39544014',
              'doi': '10.1177/13872877241291253',
              'title': 'Investigating the efficacy of ergothioneine to delay cognitive decline in mild cognitively '
                       'impaired subjects: A pilot study',
              'authors': 'Yau YF et al.',
              'journal': 'J Alzheimers Dis',
              'year': '2024',
              'types': ['Journal Article', 'Randomized Controlled Trial', "Research Support, Non-U.S. Gov't"]},
 '39564533': {'pmid': '39564533',
              'doi': '10.2903/j.efsa.2024.9100',
              'title': 'Creatine and improvement in cognitive function: Evaluation of a health claim pursuant to '
                       'article 13(5) of regulation (EC) No 1924/2006',
              'authors': 'EFSA Panel on Nutrition, Novel Foods and Food Allergens (NDA) et al.',
              'journal': 'EFSA J',
              'year': '2024',
              'types': ['Journal Article']},
 '39640489': {'pmid': '39640489',
              'doi': '10.3389/fphar.2024.1455534',
              'title': 'Effects of administering berberine alone or in combination on type 2 diabetes mellitus: a '
                       'systematic review and meta-analysis',
              'authors': 'Wang J et al.',
              'journal': 'Front Pharmacol',
              'year': '2024',
              'types': ['Journal Article', 'Review']},
 '40001144': {'pmid': '40001144',
              'doi': '10.1186/s12964-025-02097-z',
              'title': 'CXXC5 function blockade promotes diabetic wound healing through stimulating fibroblast and '
                       'vascular endothelial cell activation',
              'authors': 'Chen Y et al.',
              'journal': 'Cell Commun Signal',
              'year': '2025',
              'types': ['Journal Article']},
 '40170083': {'pmid': '40170083',
              'doi': '10.1186/s40001-025-02500-y',
              'title': 'The TEAD4-DYNLL1 axis accelerates cell cycle progression and augments malignant properties of '
                       'lung adenocarcinoma cells',
              'authors': 'Li D et al.',
              'journal': 'Eur J Med Res',
              'year': '2025',
              'types': ['Journal Article']},
 '40887499': {'pmid': '40887499',
              'doi': '10.1038/s12276-025-01532-y',
              'title': 'Novel small molecules downregulate CDK1 expression and inhibit Wnt/β-catenin signaling in '
                       'cutaneous squamous cell carcinoma by targeting its distinct tumor-specific cellular landscape',
              'authors': 'Lee SH et al.',
              'journal': 'Exp Mol Med',
              'year': '2025',
              'types': ['Journal Article']},
 '41199218': {'pmid': '41199218',
              'doi': '10.1186/s12882-025-04558-6',
              'title': 'Effect of creatine supplementation on kidney function: a systematic review and meta-analysis',
              'authors': 'Naeini EK et al.',
              'journal': 'BMC Nephrol',
              'year': '2025',
              'types': ['Journal Article', 'Systematic Review', 'Meta-Analysis']},
 '7617761': {'pmid': '7617761',
             'doi': '10.1055/s-2006-958058',
             'title': 'Apigenin, a component of Matricaria recutita flowers, is a central benzodiazepine '
                      'receptors-ligand with anxiolytic effects',
             'authors': 'Viola H et al.',
             'journal': 'Planta Med',
             'year': '1995',
             'types': ['Journal Article', "Research Support, Non-U.S. Gov't"]},
 '9621803': {'pmid': '9621803',
             'doi': None,
             'title': '[Interaction between warfarin and coenzyme Q10]',
             'authors': 'Landbo C, Almdal TP',
             'journal': 'Ugeskr Laeger',
             'year': '1998',
             'types': ['Case Reports', 'English Abstract', 'Journal Article']}}

NEW_WEB_REFS = {'b18-fda-dsqa': {'title': 'Questions and Answers on Dietary Supplements',
                  'source': 'U.S. Food and Drug Administration',
                  'year': '2026',
                  'url': 'https://www.fda.gov/food/information-consumers-using-dietary-supplements/questions-and-answers-dietary-supplements'},
 'b18-fda-jardiance': {'title': 'Drugs@FDA: JARDIANCE (empagliflozin), NDA 204629',
                       'source': 'U.S. Food and Drug Administration',
                       'year': '2026',
                       'url': 'https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=204629'},
 'b18-fda-jardiance-label': {'title': 'JARDIANCE (empagliflozin) tablets prescribing information',
                             'source': 'U.S. Food and Drug Administration',
                             'year': '2025',
                             'url': 'https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/204629s063lbl.pdf'}}
