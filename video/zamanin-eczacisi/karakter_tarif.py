"""VoxCPM2 'tarifle ses' modu (TARIF=1) için karakter tarifleri.
Referans ses kopyalanmaz; her replik bu tarif + repliğin duygusu ile doğrudan üretilir.
Tutarlılık için her karakterin tarifi ve tohumu sabittir. Gerçek kişilere ait ses taklit edilmez.
"""
TARIF = {
    # 1665: Ayşe'nin bedenindeki Elif (genç kız)
    'ayse': 'Young Turkish woman, about eighteen, warm clear soprano voice, gentle and intelligent, natural Istanbul Turkish accent',
    # 2026: Elif'in bedenindeki Ayşe / sezon 3'te Elif (yirmilerinin sonunda kadın eczacı)
    'ayseg': 'Turkish woman in her late twenties, soft warm mezzo voice, kind and thoughtful pharmacist, natural Istanbul Turkish accent',
    'huseyin': 'Turkish man in his late fifties, deep warm fatherly baritone voice, gentle and slightly husky',
    'hekim': 'Turkish man in his forties, firm proud tenor voice, educated and slightly arrogant, clear diction',
    'kadi': 'Elderly Turkish man in his sixties, slow solemn authoritative bass voice, wise judge',
    'yusuf': 'Turkish boy about fourteen, bright eager young voice, energetic apprentice',
    'riza': 'Turkish man in his fifties, rough friendly voice of a fisherman, plain speech',
    'denizci': 'Turkish sea captain in his forties, strong weathered loud-ish baritone voice, sailor',
    'subasi': 'Turkish man in his forties, stern commanding police chief voice, deep and sharp',
    'fatma': 'Turkish woman in her thirties, warm emotional mother voice, expressive',
    'zehra': 'Elderly Turkish woman in her seventies, thin warm grandmotherly voice',
    'leyla': 'Turkish girl about ten, small soft child voice',
    'mehmet': 'Turkish boy about eight, small weak child voice',
    'kemal': 'Turkish man in his late fifties, warm calm deep baritone voice, kind pharmacist grandfather',
    'deniz': 'Young Turkish man about nineteen, friendly energetic tenor voice, university student, casual modern speech',
    'lokman': 'Young Turkish man about eighteen, soft sincere gentle tenor voice, calm apprentice',
    'hizir': 'Elderly Turkish man in his late seventies, slow deep gravelly wise voice, kind old master',
}

# Ses perdesi aralığı (Hz, repliğin ortanca perdesi). Tarif modunda aralık dışına düşen replik
# (ör. erkek karakterin kadın sesiyle çıkması) atılır ve farklı tohumla yeniden üretilir.
ERKEK, KADIN, COCUK = (80, 165), (165, 330), (200, 400)
PERDE = {
    'ayse': KADIN, 'ayseg': KADIN, 'fatma': KADIN, 'zehra': KADIN, 'leyla': COCUK, 'mehmet': COCUK,
    'huseyin': ERKEK, 'hekim': ERKEK, 'kadi': ERKEK, 'riza': ERKEK, 'denizci': ERKEK, 'subasi': ERKEK,
    'kemal': ERKEK, 'deniz': ERKEK, 'lokman': ERKEK, 'hizir': ERKEK, 'yusuf': (110, 260),
}
