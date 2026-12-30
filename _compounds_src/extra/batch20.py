NEW_COMPOUNDS = [
 {'slug': 'tropisetron',
  'name': 'Tropisetron',
  'aka': ['Navoban', 'ICS 205-930'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Small molecule (not a peptide), 5-HT3 receptor antagonist that is also an alpha7 nicotinic partial agonist',
  'status': 'Prescription anti-nausea drug in some countries outside the US (for example an active registration in '
            'Australia); we found no FDA approval. Its use for cognition is experimental',
  'tagline': 'An anti-nausea drug that also switches on the alpha7 nicotinic receptor; small, short trials in '
             'schizophrenia reported better attention and sensory gating.',
  'overview': ['Tropisetron is a serotonin 5-HT3 receptor antagonist used mainly to prevent nausea and vomiting caused '
               'by chemotherapy [[10882164]]. It is registered as a medicine in Australia [[b20-tga-tropisetron]], and '
               'an Irish licence for the Navoban injection was withdrawn in 2000 [[b20-hpra-navoban]]. We found no '
               'FDA approval for it.',
               'Its interest as a cognitive compound comes from a second action: a drug-discovery team at AstraZeneca '
               'found it is a potent, selective partial agonist at the alpha7 nicotinic acetylcholine receptor, '
               'something other 5-HT3 blockers such as ondansetron lack [[11212100]].',
               'The human cognition data come from a few small trials in people with schizophrenia, most of them from '
               'one Chinese-US research network [[22952075]] [[32349117]], plus one Japanese trial [[20573264]].'],
  'mechanism': ['At the alpha7 nicotinic receptor, a calcium-permeable ion channel found in memory-related brain '
                'areas, tropisetron acts as a partial agonist [[11212100]] [[15781147]]. In frog eggs expressing human '
                'receptors, very low levels of tropisetron also made alpha7-containing receptors respond more strongly '
                'to small pulses of acetylcholine, a "priming" effect [[28259598]].',
                'It blocks 5-HT3 receptors, which is the basis of its anti-nausea use [[10882164]], and it also '
                'inhibits the alpha3beta4 nicotinic receptor subtype [[15781147]].',
                'The proposed cognitive link is that reduced alpha7 receptor function is tied to poor sensory gating '
                '(the P50 brain-wave measure) and cognitive problems in schizophrenia, so an alpha7 agonist might '
                'help both [[22952075]].'],
  'methods': ['An 8-week randomized, double-blind, placebo-controlled trial in 40 Japanese patients with chronic '
              'schizophrenia already on risperidone (33 finished) measured P50 gating, a computerized test battery, '
              'symptoms and quality of life; with this size, several endpoints and only some reaching significance, it '
              'can suggest but not establish a cognitive benefit [[20573264]].',
              'A 10-day randomized, double-blind trial in 40 non-smoking patients with schizophrenia on risperidone '
              'compared placebo with three dose levels (10 per group) on a memory and attention battery (RBANS) and P50 '
              'gating; ten people per arm over ten days cannot show lasting or functional benefit [[22952075]].',
              'A follow-up from the same group tested a single day of treatment in another 40 patients with the same '
              'design, so it measures acute effects only [[32349117]].',
              'In animals, rats and aged rhesus monkeys were tested on object-recognition and delayed-matching memory '
              'tasks; these are acute performance tests in animals, not disease outcomes [[28259598]].'],
  'findings': ['In the 8-week trial, tropisetron improved P50 gating in non-smokers and a sustained visual attention '
               'score, but did not change symptom scores [[20573264]].',
               'In the 10-day trial, all three dose levels improved overall cognitive scores and P50 gating versus '
               'placebo, and the cognitive gains tracked the P50 change [[22952075]]. After one day of treatment, two '
               'of the three dose levels raised total cognitive scores [[32349117]].',
               'Tropisetron improved object-recognition memory in young and aged rats and delayed-matching accuracy in '
               'aged monkeys, and helped when combined with a low level of donepezil that did nothing alone '
               '[[28259598]].'],
  'safety': ['As an anti-nausea drug it has been widely used and is generally well tolerated; side effects typical of '
             'the 5-HT3 blocker class include headache, constipation and diarrhea [[31865713]] [[10882164]].',
             'In the 10-day schizophrenia trial, two patients in the highest dose group dropped out because of side '
             'effects [[22952075]]. A pediatric safety review of anti-nausea drugs said patient risk factors for rare '
             'heart rhythm problems should be considered when choosing among these agents [[30640557]].',
             'Long-term safety for cognitive use has not been studied; all cognition trials were weeks long or '
             'shorter [[20573264]] [[22952075]].'],
  'related': ['gts-21', 'galantamine', 'donepezil']},

 {'slug': '7-8-dhf',
  'name': '7,8-Dihydroxyflavone (7,8-DHF)',
  'aka': ['7,8-DHF'],
  'category': 'nootropic',
  'evidence': 'preclinical',
  'kind': 'Small molecule (not a peptide), flavone reported as a TrkB (BDNF receptor) agonist',
  'status': 'Not an approved drug; no published human trials. If sold as a dietary supplement in the US, the FDA does '
            'not review it before sale',
  'tagline': 'A flavone reported in 2010 to mimic BDNF at the TrkB receptor; many mouse studies followed, but '
             'independent labs could not reproduce the receptor activation.',
  'overview': ['7,8-Dihydroxyflavone is a small plant-type flavone that a group led by Keqiang Ye at Emory University '
               'reported in 2010 as a selective TrkB agonist, meaning it would act like brain-derived neurotrophic '
               'factor (BDNF) at its receptor [[20133810]].',
               'Since then it has been used in many animal models of brain disease, and the original group reviewed it '
               'as useful for BDNF-related disorders [[26740873]]. A later review proposed it as a nutraceutical '
               '[[34022252]]; in the US, the FDA does not approve dietary supplements before they are marketed '
               '[[b20-fda-dsqa]].',
               'Two independent groups that built careful receptor assays did not find the TrkB activation, so the '
               'core mechanism is disputed [[28831019]] [[24503862]]. We found no published human trials.'],
  'mechanism': ['The original report said 7,8-DHF binds the TrkB receptor, causes it to pair up and switch on, '
                'activates downstream signaling, and protects normal but not TrkB-lacking neurons from cell death '
                '[[20133810]].',
                'A 2017 study from Columbia University and the Broad Institute built several quantitative assays of '
                'TrkB activation, downstream signaling and gene expression; BDNF worked strongly in all of them, but '
                'the reported small-molecule TrkB agonists, 7,8-DHF among them, did not [[28831019]].',
                'An industry and foundation team screening reported small-molecule TrkB agonists alongside antibodies '
                'for Huntington\'s disease picked an antibody as its candidate for further work [[24503862]].',
                'So the mouse effects may come from TrkB, from other actions, or from both; the papers that support '
                'TrkB and the ones that do not used different assays, and this has not been settled '
                '[[28831019]] [[26740873]].'],
  'methods': ['The 2010 discovery paper used cell-based screening, cultured neurons (including TrkB-lacking neurons) '
              'and mouse models of seizure toxicity, stroke and Parkinson-type injury; it was run by the group that '
              'discovered the compound, and mouse injury models cannot show effects in people [[20133810]].',
              'The Alzheimer work gave 7,8-DHF orally for months to 5XFAD mice, which carry five human Alzheimer '
              'mutations, and measured plaques, synapses and maze memory; it comes from the same group, and this '
              'mouse line models amyloid buildup rather than the full human disease [[24022672]].',
              'The 2017 critique was an independent lab study comparing many reported agonists with BDNF across '
              'several quantitative cell assays; it tests receptor activation in cells, not effects in animals '
              '[[28831019]].',
              'The same original group found that 7,8-DHF has only modest oral bioavailability in animals and made a '
              'prodrug (R13) to raise blood and brain levels [[29295929]].'],
  'findings': ['In mice, the discovery paper reported less damage after kainic acid, smaller stroke size (dependent on '
               'TrkB) and protection in a Parkinson model [[20133810]].',
               'In 5XFAD mice, months of oral 7,8-DHF reduced amyloid deposits, preserved synapses and prevented memory '
               'loss [[24022672]]. In mice lacking BDNF in part of the prefrontal cortex, it restored a fear-memory '
               'deficit [[20133801]].',
               'The prodrug R13 reproduced these Alzheimer-model effects in mice [[29295929]] and in a separate Emory '
               'study improved nerve regrowth after sciatic nerve injury more than oral 7,8-DHF did [[35496909]].'],
  'safety': ['There are no human safety data from controlled studies. Animal studies report it as well tolerated, '
             'but these were not designed as safety studies [[26740873]].',
             'Because independent labs could not confirm its main claimed mechanism, it is unclear what it does at '
             'the receptor level in people [[28831019]].',
             'Products sold as supplements are not checked by the FDA for safety or contents before sale '
             '[[b20-fda-dsqa]].'],
  'related': ['acd856', 'dihexa', 'j-147']},

 {'slug': 'p21',
  'name': 'P021 (P21)',
  'aka': ['P21', 'Peptide 021', 'Ac-DGGL(A)G-NH2'],
  'category': 'nootropic',
  'evidence': 'preclinical',
  'kind': 'Synthetic peptide mimetic (a tetrapeptide plus an adamantane-modified glycine) derived from ciliary '
          'neurotrophic factor',
  'status': 'Not approved for any use; no human studies published',
  'tagline': 'A small peptide built from the active region of the nerve-growth protein CNTF; it improved memory and '
             'Alzheimer-type changes in mice, almost all from one lab.',
  'overview': ['P021 is a neurotrophic tetrapeptide taken from the most active region of ciliary neurotrophic factor '
               '(CNTF) by epitope mapping, with an adamantane-bearing glycine added to help it cross the blood-brain '
               'barrier and resist breakdown [[28655344]]. Its first report called it P21 (Ac-DGGLAG-NH2) [[20600002]].',
               'Nearly all published work comes from Khalid Iqbal\'s group at the New York State Institute for Basic '
               'Research in Developmental Disabilities [[20600002]] [[25046994]] [[28655344]]. A 2024 paper lists Iqbal '
               'with an affiliation to Phanes Biotech [[39592934]].',
               'We found no published human studies.'],
  'mechanism': ['The proposed mechanism is that P021 raises the expression of BDNF, which then lowers the activity of '
                'GSK3-beta, an enzyme that adds phosphate groups to tau [[25046994]].',
                'In mice it increased the birth and maturation of new neurons in the hippocampus [[20600002]] and '
                'raised markers of synaptic plasticity such as pCREB and BDNF with their downstream signaling '
                '[[34057082]].'],
  'methods': ['The first study gave P21 peripherally to normal adult C57Bl6 mice and measured learning, short-term and '
              'spatial memory, and new neuron counts; healthy-mouse memory tests cannot show benefit in disease or in '
              'people [[20600002]].',
              'Disease studies used female 3xTg-AD mice, which carry three human mutations and develop amyloid and tau '
              'changes, given P021 in their food for 12 months starting at 9 to 10 months of age [[25046994]], or from 3 '
              'months of age onward to test prevention [[28655344]] [[28387677]]; all were run by the developing lab.',
              'An independent Italian group tested P021 in human cells lacking CDKL5 and in Cdkl5 knockout mice (with '
              'Iqbal as a co-author); it is one of the few outside tests [[39592934]].'],
  'findings': ['In normal mice, P21 improved learning and memory and increased neurogenesis in the dentate gyrus '
               '[[20600002]].',
               'In 3xTg-AD mice, a year of P021 reduced abnormal tau phosphorylation, lowered soluble amyloid-beta and '
               'rescued cognition, neurogenesis and synaptic plasticity [[25046994]]. Starting early prevented dendritic '
               'and synaptic loss and memory impairment [[28655344]], reduced amyloid and tau pathology and lowered the '
               'death rate [[28387677]]. Treatment from birth also prevented early deficits [[34057082]].',
               'In the CDKL5 model, P021 corrected problems in human cells, but chronic treatment in knockout mice did '
               'not raise brain BDNF, did not fix brain structure and gave only limited behavioral benefit [[39592934]].'],
  'safety': ['There are no human safety data.',
             'Animal studies from the developing lab did not report harms, but they were efficacy studies, not formal '
             'toxicology [[25046994]] [[28387677]].',
             'The mixed result from the outside CDKL5 study shows that effects seen in one mouse model do not always '
             'carry over to another [[39592934]].'],
  'related': ['cerebrolysin', 'nsi-189', 'dihexa']},

 {'slug': 'cutamesine',
  'name': 'Cutamesine (SA4503)',
  'aka': ['SA4503', 'SA-4503'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Small molecule (not a peptide), piperazine sigma-1 receptor agonist',
  'status': 'Investigational; not approved for any use. It reached a phase 2 stroke-recovery trial',
  'tagline': 'A selective sigma-1 receptor agonist that helped memory in rats; its one published stroke trial missed '
             'its main goal.',
  'overview': ['Cutamesine (SA4503) is a piperazine compound that Santen Pharmaceutical scientists described in 1996 as '
               'a potent, selective sigma-1 receptor agonist [[8813641]].',
               'It was later developed by M\'s Science Corporation, which ran a phase 2 trial for recovery after '
               'ischemic stroke [[25270629]]. A carbon-11 labeled version is used as a PET tracer to image sigma-1 '
               'receptors [[25449772]].'],
  'mechanism': ['The sigma-1 receptor is a chaperone protein at the junction between the endoplasmic reticulum and '
                'mitochondria [[25616094]]. Cutamesine binds it with high affinity, with about 100-fold weaker binding to '
                'sigma-2 and little binding to 36 other receptors and channels tested [[8813641]].',
                'In rats it raised acetylcholine release in the frontal cortex but not the striatum [[9062689]].',
                'In cell and animal models it reduced endoplasmic reticulum stress and mitochondrial damage '
                '[[29424796]] [[25616094]], effects that were blocked by a sigma-1 antagonist in the retina study '
                '[[25616094]].'],
  'methods': ['The phase 2 trial randomized 60 patients 48 to 72 hours after ischemic stroke to two dose levels or '
              'placebo for 28 days, and measured neurological scores (NIHSS) at day 56; it was sponsored and partly '
              'authored by the developer, and the positive subgroup results were found only in post hoc analysis, '
              'which can generate but not confirm a hypothesis [[25270629]].',
              'Memory claims rest on rat models in which memory was impaired by scopolamine [[9062689]] or by REM '
              'sleep deprivation, the latter combined with PET receptor-occupancy measurements [[25449772]]; these show '
              'reversal of induced deficits, not enhancement in healthy people.',
              'Protective effects come from rat cardiac-arrest and mouse light-damage models [[29424796]] '
              '[[25616094]].'],
  'findings': ['In the stroke trial, neither dose beat placebo on the main neurological score or on disability and '
               'daily-living scales; in a post hoc look at more severely affected patients, the higher dose group '
               'improved more [[25270629]].',
               'In rats it reversed scopolamine-induced memory impairment without the catalepsy seen with tacrine '
               '[[9062689]]. It reversed memory loss from REM sleep deprivation at a level that occupied most brain '
               'sigma-1 receptors, while a lower level with nearly as much occupancy did not help, so the authors '
               'suggested other targets may also matter [[25449772]].',
               'It improved neurological scores after cardiac arrest in rats [[29424796]] and protected '
               'photoreceptors from light damage in mice [[25616094]].'],
  'safety': ['In the 60-patient stroke trial, both dose levels were tolerated, with no significant differences from '
             'placebo in adverse or serious adverse events over 28 days of treatment [[25270629]].',
             'Longer-term human safety data are not published, and the trial was too small to detect uncommon side '
             'effects [[25270629]].'],
  'related': ['j-147', 'nsi-189', 'donepezil']},

 {'slug': 'acd856',
  'name': 'ACD856',
  'aka': ['ACD-856'],
  'category': 'nootropic',
  'evidence': 'limited',
  'kind': 'Small molecule (not a peptide), triazinetrione positive allosteric modulator of Trk (neurotrophin) '
          'receptors',
  'status': 'Investigational; not approved for any use. Only phase 1 studies in healthy volunteers are published',
  'tagline': 'A Swedish company\'s pill that boosts signaling through the NGF and BDNF receptors; it has passed early '
             'safety studies but has no efficacy data in patients yet.',
  'overview': ['ACD856 is a pan-Trk positive allosteric modulator developed by AlzeCure Pharma for Alzheimer\'s '
               'disease and other conditions with impaired cognition [[37446337]] [[38353689]].',
               'It came out of a screen of 25,000 molecules that first found ACD855 (ponazuril), a related '
               'triazinetrione [[34440640]]. ACD855 turned out to have too long a half-life in people, so the company '
               'moved to ACD856 [[38353689]].',
               'All published preclinical and clinical work so far comes from the company and its contract research '
               'partners [[34440640]] [[37874100]] [[39204102]].'],
  'mechanism': ['As a positive allosteric modulator, ACD856 does not switch on the receptor by itself; it boosts the '
                'signaling of the natural neurotrophins NGF and BDNF at their receptors TrkA and TrkB [[34440640]].',
                'In cells it enhanced NGF-driven neurite growth, increased TrkB phosphorylation and raised BDNF in '
                'cultured neurons, and it raised BDNF in the brains of old mice [[37446337]].',
                'Its memory effects in rodent tests depended on TrkB [[34440640]].'],
  'methods': ['A phase 0 intravenous microdose study in 6 healthy men, followed by a randomized, double-blind, '
              'placebo-controlled single-ascending-dose study in 56 healthy subjects, measured safety and blood levels '
              'only; it was run by AlzeCure and a contract research organization and cannot show any benefit '
              '[[38353689]].',
              'A randomized, double-blind, placebo-controlled multiple-ascending-dose study in 24 healthy adults over 7 '
              'days measured safety, blood and spinal-fluid levels, and EEG changes as a sign that the drug reaches '
              'the brain; EEG is a marker of target engagement, not of improved thinking [[37874100]].',
              'Efficacy evidence comes from company-run rodent studies: memory tests in rats and mice, including '
              'old mice [[34440640]], and the forced swim test for antidepressant-like activity [[37394539]].'],
  'findings': ['A single treatment restored age-related memory deficits in 18-month-old mice to the level of '
               '2-month-old mice [[34440640]].',
               'In the forced swim test, ACD856 and related Trk modulators showed antidepressant-like effects in '
               'rodents, and repeated treatment gave an effect that lasted up to seven days [[37394539]] [[37446337]].',
               'In healthy volunteers, it was absorbed quickly, had nearly complete oral bioavailability and a '
               'half-life of about 20 hours, reached the spinal fluid, and produced dose-related EEG changes '
               '[[38353689]] [[37874100]].'],
  'safety': ['In the published phase 1 studies, it was well tolerated, with no serious adverse events and no '
             'treatment- or dose-related trends in safety measures, including ECGs [[38353689]] [[37874100]].',
             'These were short studies in small numbers of healthy volunteers, so long-term safety and effects in '
             'older or ill people are unknown [[37874100]].'],
  'related': ['7-8-dhf', 'dihexa', 'tak-653']},

 {'slug': 'gts-21',
  'name': 'GTS-21 (DMXB-A)',
  'aka': ['DMXB-A', 'DMXBA', '3-(2,4-dimethoxybenzylidene)anabaseine'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Small molecule (not a peptide), anabaseine derivative and alpha7 nicotinic partial agonist',
  'status': 'Investigational; not approved for any use. Tested in phase 2 trials in schizophrenia',
  'tagline': 'A nicotine-like compound built from a marine animal toxin that targets the alpha7 receptor; a small '
             'schizophrenia trial missed its cognitive goal.',
  'overview': ['GTS-21, also called DMXB-A, belongs to a family of nicotinic agonists built from anabaseine, a toxin '
               'from a marine animal [[10942043]].',
               'Most of its human testing was done by a Colorado-based research team studying schizophrenia, working '
               'with co-authors from the University of Florida, where the anabaseine series was studied [[16754836]] [[18381905]].',
               'It was also tested in healthy volunteers in an endotoxin model of inflammation [[21368716]].'],
  'mechanism': ['In rats, GTS-21 selectively activates alpha7 nicotinic receptors and moderately blocks alpha4beta2 '
                'receptors [[10942043]].',
                'It is a much weaker partial agonist at human alpha7 receptors than at rat ones, while its main human '
                'metabolite, 4-OH-GTS-21, works on both, so some of its effects in primates may come from that '
                'metabolite [[9864273]] [[10942043]].',
                'Alpha7 receptors also sit on immune cells and are part of the vagus nerve\'s anti-inflammatory '
                'reflex, which is why it was tested against endotoxin-driven inflammation [[21368716]].'],
  'methods': ['A proof-of-concept randomized, double-blind crossover trial in 12 non-smoking patients with '
              'schizophrenia on antipsychotics compared two dose levels and placebo on a cognitive battery (RBANS) and '
              'P50 gating; with 12 people and short treatment periods, it can only point to a signal [[16754836]].',
              'A phase 2 randomized, double-blind, three-arm crossover trial in 31 patients gave each treatment for 4 '
              'weeks at two sites and used the MATRICS cognitive battery as the main measure plus symptom scales; '
              'crossover designs can carry effects from one period into the next [[18381905]].',
              'A placebo-controlled pilot in 14 healthy young men measured cytokines after an injected endotoxin; it '
              'tests a biological response, not a clinical outcome [[21368716]].'],
  'findings': ['In the 12-patient trial, cognitive scores and P50 gating improved, most clearly at the lower dose level '
               '[[16754836]].',
               'In the 31-patient phase 2 trial, there were no significant differences from placebo on the MATRICS '
               'cognitive measures; negative symptoms improved at the higher dose level [[18381905]]. An fMRI '
               'substudy reported changes in default-network activity that depended on a CHRNA7 gene variant '
               '[[20728875]].',
               'In the endotoxin study, GTS-21 did not change the overall cytokine response versus placebo; people with '
               'higher blood levels had lower cytokines, and blood levels varied widely between people [[21368716]].'],
  'safety': ['In the phase 2 trial, five people developed mild tremor and nearly half had mild nausea while taking it '
             '[[18381905]].',
             'In the proof-of-concept trial, one person was withdrawn because of a temporary drop in white blood cell '
             'count [[16754836]].',
             'A review of early studies described it as much less toxic than nicotine in animals and well tolerated '
             'in phase 1 [[10942043]].'],
  'related': ['tropisetron', 'galantamine', 'huperzine-a']},

 {'slug': 'ipidacrine',
  'name': 'Ipidacrine (Neuromidin)',
  'aka': ['Neuromidin', 'Axamon', 'Amiridine', 'NIK-247'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Small molecule (not a peptide), aminoquinoline related to tacrine; cholinesterase inhibitor and potassium '
          'channel blocker',
  'status': 'Prescription drug registered in Russia (Neuromidin); not FDA-approved',
  'tagline': 'A Russian prescription drug that both slows acetylcholine breakdown and blocks potassium channels; most '
             'of its trials are for nerve disorders and are small and open-label.',
  'overview': ['Ipidacrine, also called amiridine, is an aminoquinoline cholinesterase inhibitor [[3792960]] '
               '[[9656230]]. It is registered in Russia as Neuromidin for nerve and muscle disorders, recovery after '
               'brain injury with motor or cognitive problems, and intestinal atony [[b20-vidal-neuromidin]].',
               'In Japan it was studied as NIK-247 as an anti-dementia candidate [[9656230]]. We found no FDA approval.',
               'Most clinical studies come from Russia and focus on peripheral nerve conditions rather than '
               'cognition [[41782533]].'],
  'mechanism': ['Its Russian product information describes two actions: reversible inhibition of cholinesterase at '
                'synapses and blockade of potassium channels in nerve and muscle cell membranes, both of which '
                'strengthen nerve signal transmission [[b20-vidal-neuromidin]].',
                'In a mouse learning study, its behavioral profile resembled the potassium channel blocker '
                '4-aminopyridine more than the cholinesterase inhibitor physostigmine, which suppressed activity and '
                'slowed learning [[3792960]].',
                'In rats it entered the brain within minutes, with higher levels in the cortex and hippocampus '
                '[[9656230]].'],
  'methods': ['A 2026 meta-analysis by Russian neurologists pooled 12 studies with 4,309 adults with peripheral '
              'neuropathy, measuring pain scores and nerve conduction; it pools mostly add-on studies of variable '
              'design, so it cannot remove their biases [[41782533]].',
              'Typical individual studies are open-label: for example 90 patients with diabetic neuropathy assigned to '
              'two ipidacrine regimens or usual care for 60 days [[41661017]], or 92 outpatients with carpal-tunnel-type '
              'syndromes given ipidacrine on top of standard care for 4 weeks [[33728848]]. Without blinding or '
              'placebo, symptom scores are prone to expectation effects.',
              'Cognition evidence is mainly from rodents with scopolamine-induced memory loss [[9656230]]. A Cochrane '
              'review of cholinergic drugs for tardive dyskinesia included ipidacrine among agents tested but found '
              'all trials small and poorly reported [[29553158]].'],
  'findings': ['In the neuropathy meta-analysis, adding ipidacrine reduced pain and improved nerve conduction more than '
               'comparison treatment, without a meaningful rise in side effects [[41782533]].',
               'In the open-label diabetic neuropathy study, both ipidacrine groups improved on neuropathy and pain '
               'scales, with a small improvement on a cognitive screening test (MMSE) [[41661017]].',
               'In rats it reversed scopolamine-induced spatial memory deficits [[9656230]], and in diabetic rats it '
               'improved erectile function in a study co-authored by staff of a Russian drug company [[35007992]].'],
  'safety': ['Listed side effects are mostly cholinergic: salivation, sweating, nausea, diarrhea, slow heart rate, '
             'increased bronchial secretions and bronchospasm, with seizures also listed; it is contraindicated in '
             'epilepsy, angina, marked bradycardia, asthma, intestinal or urinary obstruction, pregnancy and under 18 '
             '[[b20-vidal-neuromidin]].',
             'The trials report good tolerability, but most were open-label and short [[41661017]] [[41782533]].'],
  'related': ['donepezil', 'huperzine-a', 'galantamine']},

 {'slug': 'nicergoline',
  'name': 'Nicergoline (Sermion)',
  'aka': ['Sermion', 'FI-6714'],
  'category': 'nootropic',
  'evidence': 'trials',
  'kind': 'Small molecule (not a peptide), semi-synthetic ergot alkaloid derivative',
  'status': 'Prescription drug in many countries outside the US; not FDA-approved. Restricted in the EU since 2013 to '
            'fewer uses because of fibrosis and ergotism risk',
  'tagline': 'A decades-old ergot drug for older adults with cognitive decline; older trials favored it on global and '
             'behavior scales, and the EU narrowed its uses over fibrosis risk.',
  'overview': ['Nicergoline is an ergot derivative that has been used for more than three decades in over fifty '
               'countries for cognitive, mood and behavior problems in older people [[11687175]]. We found no FDA '
               'approval.',
               'In 2013 the European Medicines Agency recommended that ergot derivatives, including nicergoline, no '
               'longer be used for several conditions such as age-related cognitive impairment outside dementia, '
               'because the benefits did not outweigh the risk of fibrosis and ergotism; uses for dementia approved in '
               'some member states were kept [[b20-ema-ergot]].'],
  'mechanism': ['It blocks alpha-1 adrenergic receptors, which widens blood vessels and increases blood flow; reviews '
                'also describe effects on cholinergic and catecholamine signaling, reduced platelet clumping and '
                'antioxidant actions [[18666801]].',
                'It belongs to a different chemical subgroup from ergotamine and has its own receptor profile at '
                'adrenergic, serotonin and dopamine receptors [[25712664]]. A 2024 lab study found it also blocks the '
                '5-HT3A receptor channel [[39849925]].'],
  'methods': ['A 2001 Cochrane review pooled 14 double-blind, randomized, placebo-controlled trials in older people '
              'with mild to moderate cognitive impairment of mixed causes, lasting 2 to 12 months; the trials used '
              'different diagnostic criteria and scales, only completers could be analyzed, and some data came from the '
              'manufacturer [[11687175]].',
              'A small observational study in Parkinson\'s disease dementia compared 9 treated with 14 untreated '
              'patients over 12 months using brain blood-flow scans; without randomization it cannot show cause '
              '[[31431403]].',
              'The EMA review weighed reports of fibrosis and ergotism against benefit across ergot derivatives; it is '
              'a regulatory safety review rather than a trial [[b20-ema-ergot]].'],
  'findings': ['In the Cochrane review, nicergoline beat placebo on a geriatric behavior scale and on clinician global '
               'impression, and on the MMSE at 12 months, but not on the ADAS-Cog in Alzheimer\'s patients; the '
               'reviewers said the Alzheimer\'s-specific trials were too small to give a definite answer [[11687175]].',
               'In the Parkinson\'s dementia study, cognitive test scores did not differ, though treated patients showed '
               'less decline in regional blood flow [[31431403]].',
               'A favorable review reported improvements in dementia, balance disorders and stroke rehabilitation, but '
               'noted that vascular-disorder evidence comes from short, small studies [[18666801]].'],
  'safety': ['In the Cochrane review, adverse events were mildly more common than on placebo [[11687175]].',
             'The EMA review found an increased risk of fibrosis, which can be serious and hard to reverse, and of '
             'ergotism with ergot derivatives as a group [[b20-ema-ergot]]. One review noted that the studies it '
             'examined did not report fibrosis or ergotism with nicergoline itself [[25712664]].',
             'Ergot derivatives that stimulate the 5-HT2B receptor are linked to heart valve disease; that link has '
             'been shown for drugs such as pergolide and cabergoline, not specifically for nicergoline [[25712664]].'],
  'related': ['vinpocetine', 'piracetam', 'donepezil']},
]

NEW_REFS = {
 '3792960': {'pmid': '3792960', 'doi': '10.1254/fpj.88.299',
             'title': '[Effects of amiridin on ambulatory activity and the discrete shuttle avoidance response in mice]',
             'authors': 'Kuribara H', 'journal': 'Nihon Yakurigaku Zasshi', 'year': '1986',
             'types': ['English Abstract', 'Journal Article']},
 '8813641': {'pmid': '8813641', 'doi': '10.1016/0014-2999(96)00201-4',
             'title': 'Binding properties of SA4503, a novel and selective sigma 1 receptor agonist',
             'authors': 'Matsuno K et al.', 'journal': 'Eur J Pharmacol', 'year': '1996',
             'types': ['Journal Article']},
 '9062689': {'pmid': '9062689', 'doi': '10.1016/s0166-4328(97)86074-3',
             'title': 'SA4503, a novel cognitive enhancer, with sigma 1 receptor agonistic properties',
             'authors': 'Matsuno K et al.', 'journal': 'Behav Brain Res', 'year': '1997',
             'types': ['Journal Article']},
 '9656230': {'pmid': '9656230', 'doi': '',
             'title': 'Ipidacrine (NIK-247), a novel antidementia, rapidly enters the brain and improves '
                      'scopolamine-induced amnesia in rats during the Morris water maze task',
             'authors': 'Onodera K et al.', 'journal': 'Nihon Shinkei Seishin Yakurigaku Zasshi', 'year': '1998',
             'types': ['Journal Article']},
 '9864273': {'pmid': '9864273', 'doi': '',
             'title': 'Analysis of 3-(4-hydroxy, 2-Methoxybenzylidene)anabaseine selectivity and activity at human and '
                      'rat alpha-7 nicotinic receptors',
             'authors': 'Meyer EM et al.', 'journal': 'J Pharmacol Exp Ther', 'year': '1998',
             'types': ['Comparative Study', 'Journal Article']},
 '10882164': {'pmid': '10882164', 'doi': '10.2165/00003495-200059060-00008',
              'title': 'Tropisetron: an update of its use in the prevention of chemotherapy-induced nausea and vomiting',
              'authors': 'Simpson K et al.', 'journal': 'Drugs', 'year': '2000',
              'types': ['Journal Article', 'Review']},
 '10942043': {'pmid': '10942043', 'doi': '10.1016/s0166-4328(00)00211-4',
              'title': "The brain alpha7 nicotinic receptor may be an important therapeutic target for the treatment of "
                       "Alzheimer's disease: studies with DMXBA (GTS-21)",
              'authors': 'Kem WR', 'journal': 'Behav Brain Res', 'year': '2000',
              'types': ['Journal Article', 'Review']},
 '11212100': {'pmid': '11212100', 'doi': '10.1016/s0960-894x(00)00670-3',
              'title': 'The 5-HT3 antagonist tropisetron (ICS 205-930) is a potent and selective alpha7 nicotinic '
                       'receptor partial agonist',
              'authors': 'Macor JE et al.', 'journal': 'Bioorg Med Chem Lett', 'year': '2001',
              'types': ['Journal Article']},
 '11687175': {'pmid': '11687175', 'doi': '10.1002/14651858.CD003159',
              'title': 'Efficacy of nicergoline in dementia and other age associated forms of cognitive impairment',
              'authors': 'Fioravanti M et al.', 'journal': 'Cochrane Database Syst Rev', 'year': '2001',
              'types': ['Journal Article', 'Systematic Review']},
 '15781147': {'pmid': '15781147', 'doi': '10.1016/j.neulet.2004.12.025',
              'title': 'Molecular dissection of tropisetron, an alpha7 nicotinic acetylcholine receptor-selective '
                       'partial agonist',
              'authors': 'Papke RL et al.', 'journal': 'Neurosci Lett', 'year': '2005',
              'types': ['Journal Article']},
 '16754836': {'pmid': '16754836', 'doi': '10.1001/archpsyc.63.6.630',
              'title': 'Proof-of-concept trial of an alpha7 nicotinic agonist in schizophrenia',
              'authors': 'Olincy A et al.', 'journal': 'Arch Gen Psychiatry', 'year': '2006',
              'types': ['Comparative Study', 'Journal Article', 'Randomized Controlled Trial']},
 '18381905': {'pmid': '18381905', 'doi': '10.1176/appi.ajp.2008.07071135',
              'title': 'Initial phase 2 trial of a nicotinic agonist in schizophrenia',
              'authors': 'Freedman R et al.', 'journal': 'Am J Psychiatry', 'year': '2008',
              'types': ['Clinical Trial, Phase II', 'Journal Article', 'Randomized Controlled Trial']},
 '18666801': {'pmid': '18666801', 'doi': '10.2165/00044011-200828090-00001',
              'title': 'Therapeutic use of nicergoline',
              'authors': 'Winblad B et al.', 'journal': 'Clin Drug Investig', 'year': '2008',
              'types': ['Journal Article', 'Review']},
 '20133801': {'pmid': '20133801', 'doi': '10.1073/pnas.0909359107',
              'title': 'Prelimbic cortical BDNF is required for memory of learned fear but not extinction or innate fear',
              'authors': 'Choi DC et al.', 'journal': 'Proc Natl Acad Sci U S A', 'year': '2010',
              'types': ['Journal Article']},
 '20133810': {'pmid': '20133810', 'doi': '10.1073/pnas.0913572107',
              'title': 'A selective TrkB agonist with potent neurotrophic activities by 7,8-dihydroxyflavone',
              'authors': 'Jang SW et al.', 'journal': 'Proc Natl Acad Sci U S A', 'year': '2010',
              'types': ['Journal Article']},
 '20573264': {'pmid': '20573264', 'doi': '10.1186/1744-859X-9-27',
              'title': 'A randomised, double-blind, placebo-controlled trial of tropisetron in patients with '
                       'schizophrenia',
              'authors': 'Shiina A et al.', 'journal': 'Ann Gen Psychiatry', 'year': '2010',
              'types': ['Journal Article']},
 '20600002': {'pmid': '20600002', 'doi': '10.1016/j.febslet.2010.06.025',
              'title': 'Neurotrophic peptides incorporating adamantane improve learning and memory, promote neurogenesis '
                       'and synaptic plasticity in mice',
              'authors': 'Li B et al.', 'journal': 'FEBS Lett', 'year': '2010',
              'types': ['Journal Article']},
 '20728875': {'pmid': '20728875', 'doi': '10.1016/j.biopsych.2010.07.004',
              'title': 'Effects of an alpha 7-nicotinic agonist on default network activity in schizophrenia',
              'authors': 'Tregellas JR et al.', 'journal': 'Biol Psychiatry', 'year': '2011',
              'types': ['Clinical Trial, Phase II', 'Journal Article', 'Randomized Controlled Trial']},
 '21368716': {'pmid': '21368716', 'doi': '10.1097/SHK.0b013e3182168d56',
              'title': 'Effects of the alpha7 nicotinic acetylcholine receptor agonist GTS-21 on the innate immune '
                       'response in humans',
              'authors': 'Kox M et al.', 'journal': 'Shock', 'year': '2011',
              'types': ['Journal Article', 'Randomized Controlled Trial']},
 '22952075': {'pmid': '22952075', 'doi': '10.1176/appi.ajp.2012.11081289',
              'title': 'Short-term tropisetron treatment and cognitive and P50 auditory gating deficits in schizophrenia',
              'authors': 'Zhang XY et al.', 'journal': 'Am J Psychiatry', 'year': '2012',
              'types': ['Journal Article', 'Randomized Controlled Trial']},
 '24022672': {'pmid': '24022672', 'doi': '10.1038/npp.2013.243',
              'title': "7,8-dihydroxyflavone prevents synaptic loss and memory deficits in a mouse model of Alzheimer's "
                       "disease",
              'authors': 'Zhang Z et al.', 'journal': 'Neuropsychopharmacology', 'year': '2014',
              'types': ['Journal Article']},
 '24503862': {'pmid': '24503862', 'doi': '10.1371/journal.pone.0087923',
              'title': "A monoclonal antibody TrkB receptor agonist as a potential therapeutic for Huntington's disease",
              'authors': 'Todd D et al.', 'journal': 'PLoS One', 'year': '2014',
              'types': ['Journal Article']},
 '25046994': {'pmid': '25046994', 'doi': '10.1016/j.nbd.2014.07.001',
              'title': 'Disease modifying effect of chronic oral treatment with a neurotrophic peptidergic compound in a '
                       "triple transgenic mouse model of Alzheimer's disease",
              'authors': 'Kazim SF et al.', 'journal': 'Neurobiol Dis', 'year': '2014',
              'types': ['Journal Article']},
 '25270629': {'pmid': '25270629', 'doi': '10.1161/STROKEAHA.114.005835',
              'title': 'Phase II trial of the Sigma-1 receptor agonist cutamesine (SA4503) for recovery enhancement after '
                       'acute ischemic stroke',
              'authors': 'Urfer R et al.', 'journal': 'Stroke', 'year': '2014',
              'types': ['Clinical Trial, Phase II', 'Journal Article', 'Multicenter Study',
                        'Randomized Controlled Trial']},
 '25449772': {'pmid': '25449772', 'doi': '10.1007/s11307-014-0808-2',
              'title': 'Cutamesine Overcomes REM Sleep Deprivation-Induced Memory Loss: Relationship to Sigma-1 Receptor '
                       'Occupancy',
              'authors': 'Ramakrishnan NK et al.', 'journal': 'Mol Imaging Biol', 'year': '2015',
              'types': ['Journal Article']},
 '25616094': {'pmid': '25616094', 'doi': '10.1016/j.exer.2015.01.017',
              'title': 'Effect of a sigma-1 receptor agonist, cutamesine dihydrochloride (SA4503), on photoreceptor cell '
                       'death against light-induced damage',
              'authors': 'Shimazawa M et al.', 'journal': 'Exp Eye Res', 'year': '2015',
              'types': ['Journal Article']},
 '25712664': {'pmid': '25712664', 'doi': '10.1016/j.pharep.2014.10.010',
              'title': 'Ergotamine and nicergoline - facts and myths',
              'authors': 'Zajdel P et al.', 'journal': 'Pharmacol Rep', 'year': '2015',
              'types': ['Journal Article', 'Review']},
 '26740873': {'pmid': '26740873', 'doi': '10.1186/s40035-015-0048-7',
              'title': '7,8-dihydroxyflavone, a small molecular TrkB agonist, is useful for treating various '
                       'BDNF-implicated human disorders',
              'authors': 'Liu C et al.', 'journal': 'Transl Neurodegener', 'year': '2016',
              'types': ['Journal Article', 'Review']},
 '28259598': {'pmid': '28259598', 'doi': '10.1016/j.neuropharm.2017.02.025',
              'title': 'Tropisetron sensitizes alpha7 containing nicotinic receptors to low levels of acetylcholine in '
                       'vitro and improves memory-related task performance in young and aged animals',
              'authors': 'Callahan PM et al.', 'journal': 'Neuropharmacology', 'year': '2017',
              'types': ['Journal Article']},
 '28387677': {'pmid': '28387677', 'doi': '10.3233/JAD-170075',
              'title': 'Prevention of Amyloid-beta and Tau Pathologies, Associated Neurodegeneration, and Cognitive '
                       'Deficit by Early Treatment with a Neurotrophic Compound',
              'authors': 'Baazaoui N et al.', 'journal': 'J Alzheimers Dis', 'year': '2017',
              'types': ['Journal Article']},
 '28655344': {'pmid': '28655344', 'doi': '10.1186/s13195-017-0273-7',
              'title': 'Prevention of dendritic and synaptic deficits and cognitive impairment with a neurotrophic '
                       'compound',
              'authors': 'Baazaoui N et al.', 'journal': 'Alzheimers Res Ther', 'year': '2017',
              'types': ['Journal Article']},
 '28831019': {'pmid': '28831019', 'doi': '10.1126/scisignal.aal1670',
              'title': 'Multiplex quantitative assays indicate a need for reevaluating reported small-molecule TrkB '
                       'agonists',
              'authors': 'Boltaev U et al.', 'journal': 'Sci Signal', 'year': '2017',
              'types': ['Journal Article']},
 '29295929': {'pmid': '29295929', 'doi': '10.1073/pnas.1718683115',
              'title': "The prodrug of 7,8-dihydroxyflavone development and therapeutic efficacy for treating "
                       "Alzheimer's disease",
              'authors': 'Chen C et al.', 'journal': 'Proc Natl Acad Sci U S A', 'year': '2018',
              'types': ['Journal Article']},
 '29424796': {'pmid': '29424796', 'doi': '10.1097/SHK.0000000000001119',
              'title': 'Activation of Sigma-1 Receptor by Cutamesine Attenuates Neuronal Apoptosis by Inhibiting '
                       'Endoplasmic Reticulum Stress and Mitochondrial Dysfunction in a Rat Model of Asphyxia Cardiac '
                       'Arrest',
              'authors': 'Qin J et al.', 'journal': 'Shock', 'year': '2019',
              'types': ['Journal Article']},
 '29553158': {'pmid': '29553158', 'doi': '10.1002/14651858.CD000207.pub2',
              'title': 'Cholinergic medication for antipsychotic-induced tardive dyskinesia',
              'authors': 'Tammenmaa-Aho I et al.', 'journal': 'Cochrane Database Syst Rev', 'year': '2018',
              'types': ['Journal Article', 'Meta-Analysis', 'Systematic Review']},
 '30640557': {'pmid': '30640557', 'doi': '10.1080/14740338.2019.1568988',
              'title': 'Safety of clinical practice guideline-recommended antiemetic agents for the prevention of acute '
                       'chemotherapy-induced nausea and vomiting in pediatric patients: a systematic review and '
                       'meta-analysis',
              'authors': 'Patel P et al.', 'journal': 'Expert Opin Drug Saf', 'year': '2019',
              'types': ['Journal Article', 'Meta-Analysis', 'Systematic Review']},
 '31431403': {'pmid': '31431403', 'doi': '10.1016/j.jocn.2019.08.048',
              'title': "Efficacy of nicergoline treatment in Parkinson's disease associated with dementia",
              'authors': 'Lee S et al.', 'journal': 'J Clin Neurosci', 'year': '2019',
              'types': ['Journal Article']},
 '31865713': {'pmid': '31865713', 'doi': '10.21037/cco.2019.11.02',
              'title': 'A narrative review of tropisetron and palonosetron for the control of chemotherapy-induced '
                       'nausea and vomiting',
              'authors': 'Yang Y et al.', 'journal': 'Chin Clin Oncol', 'year': '2020',
              'types': ['Journal Article', 'Review']},
 '32349117': {'pmid': '32349117', 'doi': '10.1038/s41386-020-0685-0',
              'title': 'One-day tropisetron treatment improves cognitive deficits and P50 inhibition deficits in '
                       'schizophrenia',
              'authors': 'Xia L et al.', 'journal': 'Neuropsychopharmacology', 'year': '2020',
              'types': ['Journal Article', 'Randomized Controlled Trial']},
 '33728848': {'pmid': '33728848', 'doi': '10.17116/jnevro202112102131',
              'title': '[Compression of nerves and senses: ipidacrine as the light at the end of the tunnel]',
              'authors': 'Merkulov YA et al.', 'journal': 'Zh Nevrol Psikhiatr Im S S Korsakova', 'year': '2021',
              'types': ['Journal Article', 'Randomized Controlled Trial']},
 '34022252': {'pmid': '34022252', 'doi': '10.1016/j.neuint.2021.105068',
              'title': 'Suggesting 7,8-dihydroxyflavone as a promising nutraceutical against CNS disorders',
              'authors': 'Paul R et al.', 'journal': 'Neurochem Int', 'year': '2021',
              'types': ['Journal Article', 'Review']},
 '34057082': {'pmid': '34057082', 'doi': '10.3233/JAD-201599',
              'title': 'Neurotrophic Treatment Initiated During Early Postnatal Development Prevents the Alzheimer-Like '
                       'Behavior and Synaptic Dysfunction',
              'authors': 'Wei W et al.', 'journal': 'J Alzheimers Dis', 'year': '2021',
              'types': ['Journal Article']},
 '34440640': {'pmid': '34440640', 'doi': '10.3390/cells10081871',
              'title': 'Identification of Novel Positive Allosteric Modulators of Neurotrophin Receptors for the '
                       'Treatment of Cognitive Dysfunction',
              'authors': 'Dahlström M et al.', 'journal': 'Cells', 'year': '2021',
              'types': ['Journal Article']},
 '35007992': {'pmid': '35007992', 'doi': '10.1016/j.esxm.2021.100477',
              'title': 'Ipidacrine (Axamon), A Reversible Cholinesterase Inhibitor, Improves Erectile Function in Male '
                       'Rats With Diabetes Mellitus-Induced Erectile Dysfunction',
              'authors': 'Bykov V et al.', 'journal': 'Sex Med', 'year': '2022',
              'types': ['Journal Article']},
 '35496909': {'pmid': '35496909', 'doi': '10.3389/fncel.2022.857664',
              'title': 'Oral Treatments With the TrkB Ligand Prodrug, R13, Promote Enhanced Axon Regeneration Following '
                       'Peripheral Nerve Injury',
              'authors': 'English AW et al.', 'journal': 'Front Cell Neurosci', 'year': '2022',
              'types': ['Journal Article']},
 '37394539': {'pmid': '37394539', 'doi': '10.1007/s00213-023-06410-x',
              'title': 'Antidepressant effects of novel positive allosteric modulators of Trk-receptor mediated '
                       'signaling - a potential therapeutic concept?',
              'authors': 'Madjid N et al.', 'journal': 'Psychopharmacology (Berl)', 'year': '2023',
              'types': ['Journal Article']},
 '37446337': {'pmid': '37446337', 'doi': '10.3390/ijms241311159',
              'title': 'Neuroprotective and Disease-Modifying Effects of the Triazinetrione ACD856, a Positive '
                       "Allosteric Modulator of Trk-Receptors for the Treatment of Cognitive Dysfunction in Alzheimer's "
                       "Disease",
              'authors': 'Parrado Fernandez C et al.', 'journal': 'Int J Mol Sci', 'year': '2023',
              'types': ['Journal Article']},
 '37874100': {'pmid': '37874100', 'doi': '10.14283/jpad.2023.89',
              'title': 'Safety, Tolerability, Pharmacokinetics and Quantitative Electroencephalography Assessment of '
                       'ACD856, a Novel Positive Allosteric Modulator of Trk-Receptors Following Multiple Doses in '
                       'Healthy Subjects',
              'authors': 'Önnestam K et al.', 'journal': "J Prev Alzheimers Dis", 'year': '2023',
              'types': ['Randomized Controlled Trial', 'Clinical Trial, Phase I', 'Journal Article']},
 '38353689': {'pmid': '38353689', 'doi': '10.1007/s00228-024-03645-1',
              'title': 'ACD856, a novel positive allosteric modulator of Trk receptors, single ascending doses in healthy '
                       'subjects: Safety and pharmacokinetics',
              'authors': 'Nilsson B et al.', 'journal': 'Eur J Clin Pharmacol', 'year': '2024',
              'types': ['Randomized Controlled Trial', 'Clinical Trial, Phase I', 'Journal Article']},
 '39204102': {'pmid': '39204102', 'doi': '10.3390/ph17080997',
              'title': "Positive Allosteric Modulators of Trk Receptors for the Treatment of Alzheimer's Disease",
              'authors': 'Forsell P et al.', 'journal': 'Pharmaceuticals (Basel)', 'year': '2024',
              'types': ['Journal Article', 'Review']},
 '39592934': {'pmid': '39592934', 'doi': '10.1186/s11689-024-09583-4',
              'title': 'Effects of a ciliary neurotrophic factor (CNTF) small-molecule peptide mimetic in an in vitro and '
                       'in vivo model of CDKL5 deficiency disorder',
              'authors': 'Mottolese N et al.', 'journal': 'J Neurodev Disord', 'year': '2024',
              'types': ['Journal Article']},
 '39849925': {'pmid': '39849925', 'doi': '10.4014/jmb.2411.11020',
              'title': 'Molecular Mechanisms of Nicergoline from Ergot Fungus in Blocking Human 5-HT3A Receptor',
              'authors': 'Pyeon M et al.', 'journal': 'J Microbiol Biotechnol', 'year': '2024',
              'types': ['Journal Article']},
 '41661017': {'pmid': '41661017', 'doi': '10.17116/jnevro2026126011106',
              'title': '[Efficacy and safety of ipidacrine (Neuromidin) in patients with diabetic polyneuropathy: '
                       'results of an open-label comparative study]',
              'authors': 'Danilov AB et al.', 'journal': 'Zh Nevrol Psikhiatr Im S S Korsakova', 'year': '2026',
              'types': ['Journal Article', 'Comparative Study']},
 '41782533': {'pmid': '41782533', 'doi': '10.17116/jnevro202612602168',
              'title': '[Systematic review and meta-analysis of clinical trials of the efficacy and safety of ipidacrine '
                       'for the treatment of peripheral neuropathies]',
              'authors': 'Amelin AV et al.', 'journal': 'Zh Nevrol Psikhiatr Im S S Korsakova', 'year': '2026',
              'types': ['Journal Article', 'Meta-Analysis', 'Systematic Review']},
}

NEW_WEB_REFS = {
 'b20-fda-dsqa': {'title': 'Questions and Answers on Dietary Supplements',
                  'source': 'U.S. Food and Drug Administration',
                  'year': '2026',
                  'url': 'https://www.fda.gov/food/information-consumers-using-dietary-supplements/questions-and-answers-dietary-supplements'},
 'b20-tga-tropisetron': {'title': 'ARTG 189943: TROPISETRON-AFT tropisetron (as hydrochloride) solution for injection',
                         'source': 'Therapeutic Goods Administration (Australia)',
                         'year': '2026',
                         'url': 'https://www.tga.gov.au/node/260529'},
 'b20-hpra-navoban': {'title': 'Withdrawn medicines: NAVOBAN (tropisetron hydrochloride) solution for injection',
                      'source': 'Health Products Regulatory Authority (Ireland)',
                      'year': '2026',
                      'url': 'https://www.hpra.ie/find-a-medicine/for-human-use/withdrawn-medicines/details/-1089'},
 'b20-ema-ergot': {'title': 'New restrictions on use of medicines containing ergot derivatives',
                   'source': 'European Medicines Agency',
                   'year': '2013',
                   'url': 'https://www.ema.europa.eu/en/news/new-restrictions-use-medicines-containing-ergot-derivatives'},
 'b20-vidal-neuromidin': {'title': 'Neuromidin (ipidacrine) tablets: product information and Russian registration',
                          'source': 'Vidal Russia drug reference',
                          'year': '2026',
                          'url': 'https://www.vidal.ru/drugs/neuromidin__4864'},
}
