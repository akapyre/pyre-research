# Where each compound is listed by Jake's partner shops (affiliate links, code PYRE).
# Paths come from each shop's own public product listing (Peptira /shop page,
# RUO.bio product sitemap), checked Dec 25, 2026. Only single-compound product
# pages whose own name or address names the compound are listed. Coded names
# (e.g. Peptira's RETA-3, TIRZ-2, SEMA-1) are left out because their pages
# don't say what compound they are.

CODE = "PYRE"

SHOPS = {
    "peptira": {"name": "Peptira", "base": "https://peptira.com/product/"},
    "ruo": {"name": "RUO.bio", "base": "https://ruo.bio/product/"},
}

LISTINGS = {
    "bpc-157": {"peptira": "bpc-157-2", "ruo": "bpc-157/"},
    "tb-500": {"peptira": "tb-500-2", "ruo": "tb-500/"},
    "ghk-cu": {"peptira": "ghk-cu-2", "ruo": "ghk-cu/"},
    "kpv": {"peptira": "kpv-2", "ruo": "kpv/"},
    "mots-c": {"peptira": "mots-c-2", "ruo": "mots-c/"},
    "tesamorelin": {"peptira": "tesamorelin-2", "ruo": "tesamorelin/"},
    "nad": {"peptira": "nad-2", "ruo": "nad-500mg/"},
    "ss-31": {"peptira": "ss-31-5"},
    "semax": {"peptira": "semax-2", "ruo": "semax/"},
    "selank": {"peptira": "selank-2", "ruo": "selank/"},
    "igf-1-lr3": {"peptira": "igf1-lr3-2", "ruo": "igf-1-lr3/"},
    "pt-141": {"peptira": "pt-141-2", "ruo": "pt-141-10mg/"},
    "5-amino-1mq": {"peptira": "5-amino-1mq-2", "ruo": "5-amino-1mq/"},
    "melanotan-ii": {"peptira": "melanotan-2-2", "ruo": "melanotan-ii-mt-2-10mg/"},
    "ipamorelin": {"peptira": "ipamorelin-2", "ruo": "ipamorelin-5mg/"},
    "aod-9604": {"peptira": "aod-9604-2", "ruo": "aod-9604/"},
    "kisspeptin": {"peptira": "kisspeptin-2", "ruo": "kisspeptin-10mg/"},
    "epitalon": {"peptira": "epitalon-2", "ruo": "epithalon/"},
    "sermorelin": {"peptira": "sermorelin-2"},
    "ara-290": {"peptira": "ara-290-2", "ruo": "ara-290-10mg/"},
    "cjc-1295": {"peptira": "cjc-1295-dac-2"},
    "oxytocin": {"peptira": "oxytocin-2", "ruo": "oxytocin-5mg/"},
    "thymosin-alpha-1": {"peptira": "ta-1-10mg", "ruo": "thymosin-alpha-1-5mg/"},
    "dsip": {"peptira": "dsip-2", "ruo": "dsip-5mg/"},
    "ll-37": {"peptira": "ll37-5", "ruo": "ll-37-5mg/"},
    "pe-22-28": {"peptira": "pe-22-28-2", "ruo": "pe-22-28/"},
    "pinealon": {"peptira": "pinealon-2", "ruo": "pinealon/"},
    "foxo4-dri": {"peptira": "fox04-dri-2", "ruo": "fox04-dri-10mg/"},
    "slu-pp-332": {"peptira": "slupp33260ct"},
    "ghrp-6": {"peptira": "ghrp-6-2", "ruo": "ghrp-6-5mg/"},
    "ghrp-2": {"ruo": "ghrp-2-5mg/"},
    "thymalin": {"peptira": "thymalin-2", "ruo": "thymalin/"},
    "dihexa": {"peptira": "dihexa60ct", "ruo": "dihexa-5mg-30-units/"},
    "tesofensine": {"peptira": "tesofensine60ct"},
    "humanin": {"ruo": "humanin/"},
    "mazdutide": {"ruo": "mazdutide/"},
    "survodutide": {"ruo": "survodutide-10mg/"},
    "cagrilintide": {"ruo": "cagrilintide/"},
    "hexarelin": {"ruo": "hexarelin/"},
    "mk-677": {"ruo": "mk677/"},
}

# Added Dec 25, 2026 (batch 6 and 7)
LISTINGS['adamax'] = {'peptira': 'adamax-2', 'ruo': 'adamax/'}
LISTINGS['nefiracetam'] = {'ruo': 'nefiracetam/'}
LISTINGS['atx-304'] = {'peptira': 'atx30460ct', 'ruo': 'atx-304/'}
LISTINGS['slu-pp-915'] = {'ruo': 'slu-pp-915/'}
LISTINGS['glutathione'] = {'peptira': 'glutathione-2', 'ruo': 'l-glutathione/'}
LISTINGS['l-carnitine'] = {'peptira': 'l-carnitine-20ml'}
LISTINGS['eloralintide'] = {'ruo': 'eloralintide-10mg/'}
LISTINGS['cjc-1295-no-dac'] = {'peptira': 'cjc-1295-nodac'}
LISTINGS['pnc-27'] = {'ruo': 'pnc-27-5mg/'}
LISTINGS['cartalax'] = {'peptira': 'cartalax', 'ruo': 'cartalax/'}
LISTINGS['cortagen'] = {'peptira': 'cortagen'}
LISTINGS['snap-8'] = {'peptira': 'snap-8-2', 'ruo': 'snap8/'}
LISTINGS['vip'] = {'peptira': 'vip-2', 'ruo': 'vip/'}
LISTINGS['hcg'] = {'ruo': 'hcg/'}

# Added Dec 25, 2026 (nootropics batch 8/9)
LISTINGS['phenylpiracetam'] = {'ruo': 'phenylpiracetam/'}

# RUO.bio links completed Dec 26, 2026 (from RUO.bio sitemap and lab-results page)
LISTINGS.setdefault('ss-31', {})['ruo'] = 'mtp131/'
LISTINGS.setdefault('cjc-1295', {})['ruo'] = 'cjc-1295/'
LISTINGS.setdefault('cjc-1295-no-dac', {})['ruo'] = 'cjc-1295/'
LISTINGS.setdefault('afamelanotide', {})['ruo'] = 'melanotan-i-mt-1-10mg/'
LISTINGS.setdefault('9-me-bc', {})['ruo'] = '9mebc/'
# orforglipron RUO.bio link removed Dec 26, 2026: the product id opened mazdutide (Jake)

# Added Dec 26, 2026 (batches 10-13)
LISTINGS['mgf'] = {'ruo': 'mgf/'}
LISTINGS['peg-mgf'] = {'ruo': 'peg-mgf-2mg/'}
LISTINGS['igf-1-des'] = {'ruo': 'igf-1-des-1mg/'}
LISTINGS['hgh-frag-176-191'] = {'ruo': 'hgh-frag-176-191-5mg/'}
LISTINGS['follistatin-344'] = {'ruo': 'follistatin-344-1mg/'}
LISTINGS['ace-031'] = {'ruo': 'ace-031-1mg/'}
LISTINGS['tp-508'] = {'ruo': 'tp-508-rusalatide-10mg/'}
LISTINGS['ahk-cu'] = {'peptira': 'ahk-cu-raw', 'ruo': 'ahk-cu/'}
LISTINGS['aicar'] = {'peptira': 'aicar-2', 'ruo': 'aicar-50mg-coming-soon/'}
LISTINGS['aniracetam'] = {'ruo': 'aniracetam/'}
LISTINGS['oxiracetam'] = {'ruo': 'oxiracetam/'}
LISTINGS['emoxypine'] = {'ruo': 'emoxypine-succinate/'}
LISTINGS['prl-8-53'] = {'ruo': 'prl-8-53-10mg-60-units/'}
LISTINGS['tak-653'] = {'ruo': 'tak-653/'}
LISTINGS['nsi-189'] = {'ruo': 'nsi189/'}
LISTINGS['gw501516'] = {'ruo': 'gw501516/'}
LISTINGS['ru58841'] = {'ruo': 'ru-58841-5-50mg-ml-30ml/'}
LISTINGS['cardiogen'] = {'ruo': 'cardiogen/'}
LISTINGS['pyrilutamide'] = {'ruo': 'kx-826/'}

# Coded GLP listings Jake confirmed (Dec 26, 2026)
LISTINGS.setdefault('retatrutide', {})['peptira'] = 'reta3-9'
LISTINGS.setdefault('tirzepatide', {})['peptira'] = 'tirz2-13'
LISTINGS.setdefault('tirzepatide', {})['ruo'] = 'ruo-2-t/'
LISTINGS.setdefault('semaglutide', {})['peptira'] = 'sma-2'

# Batches 14-18 (Dec 26, 2026)
LISTINGS['epobis'] = {'ruo': 'epobis-5mg/'}

# Batches 19-24 (Dec 30, 2026). Anabolics and SARMs get no shop links.
LISTINGS['acd856'] = {'ruo': 'acd856/'}
LISTINGS['taltirelin'] = {'ruo': 'taltirelin-10mg/'}
