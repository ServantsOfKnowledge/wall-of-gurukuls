"""Hand-picked list of schools of traditional arts for the Wall. Writes data/gurukuls.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are town or campus level. Event months are the usual month. Admissions and course dates change
every year, so they carry no month: each school's own site has them.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

LEARN = E('Courses and admissions', 'volunteer')
SHORT = E('Short courses and workshops for visitors', 'volunteer')
VISIT = E('Visit the campus by arrangement', 'open')
SHOWS = E('Student performances through the year', 'open')

A = [
 # South Asia
 ('kalakshetra', 'Kalakshetra Foundation', 'dance', 'Chennai', 'India', SA, 12.9880, 80.2600, 1936, 'https://www.kalakshetra.in',
  'Founded by Rukmini Devi Arundale by the sea at Thiruvanmiyur, a residential school of Bharatanatyam, Carnatic music and the crafts of weaving and kalamkari, taught in the old gurukul way.', [LEARN, E('Kalakshetra Art Festival', 'festival', 12), SHOWS]),
 ('kalamandalam', 'Kerala Kalamandalam', 'dance', 'Cheruthuruthy', 'India', SA, 10.7417, 76.2803, 1930, 'https://kalamandalam.ac.in',
  'Started by the poet Vallathol Narayana Menon on the banks of the Bharathapuzha to save Kathakali; students also learn Mohiniyattam, Koodiyattam, Thullal and temple percussion from the age of ten.', [LEARN, E('Morning classes open to visitors on working days', 'open'), SHOWS]),
 ('nrityagram', 'Nrityagram', 'dance', 'Hesaraghatta', 'India', SA, 13.1600, 77.4870, 1990, 'https://nrityagram.org',
  'A dance village built by Protima Gauri on the outskirts of Bengaluru, where Odissi dancers live and train together as in a gurukul.', [LEARN, VISIT]),
 ('darpana', 'Darpana Academy of Performing Arts', 'dance', 'Ahmedabad', 'India', SA, 23.0450, 72.5650, 1949, 'https://darpana.com',
  'Mrinalini Sarabhai’s school of Bharatanatyam, Kathakali and Kuchipudi on the Sabarmati, with a riverside amphitheatre.', [LEARN, SHOWS]),
 ('kathak-kendra', 'Kathak Kendra', 'dance', 'New Delhi', 'India', SA, 28.6300, 77.2400, 1964, None,
  'The national institute of Kathak under the Sangeet Natak Akademi, where the great gharanas of Lucknow, Jaipur and Banaras teach side by side.', [LEARN, SHOWS]),
 ('jnmda', 'Jawaharlal Nehru Manipur Dance Academy', 'dance', 'Imphal', 'India', SA, 24.8100, 93.9400, 1954, None,
  'Teaches Manipuri Ras Lila, Pung Cholom drum dance and Thang-Ta martial art, the living arts of the Meitei.', [LEARN, SHOWS]),
 ('seraikela', 'Government Chhau Dance Centre', 'dance', 'Seraikela', 'India', SA, 22.7000, 85.9300, None, None,
  'The school of Seraikela Chhau, the masked dance of the old princely state, kept alive by its royal family and gurus.', [LEARN, E('Chaitra Parva, the spring festival of Chhau', 'festival', 4)]),
 ('kuchipudi', 'Siddhendra Kalakshetram', 'dance', 'Kuchipudi', 'India', SA, 16.2500, 80.9800, None, None,
  'In the village that gave Kuchipudi its name, a school where boys and girls learn the dance-drama of Siddhendra Yogi.', [LEARN]),
 ('srjan', 'Srjan', 'dance', 'Bhubaneswar', 'India', SA, 20.2800, 85.8200, 1993, None,
  'The Odissi school of Guru Kelucharan Mohapatra, run by his family, with a repertoire his students now carry worldwide.', [LEARN, SHOWS]),
 ('kamalabari', 'Kamalabari Satra', 'gurukul', 'Majuli', 'India', SA, 26.9500, 94.1700, None, None,
  'One of the Vaishnava monasteries of Majuli island, where young monks learn Sattriya dance, music and mask-making as part of monastic life.', [E('Raas Leela on the island', 'festival', 11), VISIT]),
 ('margi', 'Margi', 'theatre', 'Thiruvananthapuram', 'India', SA, 8.4900, 76.9500, 1970, None,
  'A school for Kathakali and Koodiyattam, the 2,000-year-old Sanskrit theatre of Kerala, with regular performances in its own small hall.', [LEARN, SHOWS]),
 ('natanakairali', 'Natanakairali', 'theatre', 'Irinjalakuda', 'India', SA, 10.3400, 76.2100, 1975, None,
  'Founded by Gopal Venu to teach and research Koodiyattam, Nangiar Koothu and Kerala’s glove puppetry, Pavakathakali.', [LEARN, SHOWS]),
 ('ninasam', 'Ninasam', 'theatre', 'Heggodu', 'India', SA, 14.1000, 75.0400, 1949, 'https://www.ninasam.org',
  'A village theatre institute started by K. V. Subbanna, with a theatre school, a touring repertory and a famous culture course every autumn.', [LEARN, E('Ninasam culture course', 'festival', 10), E('Tirugata, the touring repertory', 'open')]),
 ('yakshagana', 'Yakshagana Kendra', 'theatre', 'Udupi', 'India', SA, 13.3500, 74.7500, 1971, None,
  'A school for Yakshagana, the all-night dance-drama of coastal Karnataka, teaching dance, singing and the craft of costumes.', [LEARN, E('Yakshagana season, from Deepavali to the monsoon', 'festival', 11)]),
 ('music-academy', 'The Music Academy', 'music', 'Chennai', 'India', SA, 13.0450, 80.2620, 1928, 'https://musicacademymadras.in',
  'Carnatic music’s great academy, with a teachers’ college and the December concert season that gathers rasikas from around the world.', [E('The December Music Season', 'festival', 12), LEARN]),
 ('itcsra', 'ITC Sangeet Research Academy', 'music', 'Kolkata', 'India', SA, 22.5000, 88.3500, 1977, 'https://www.itcsra.org',
  'A Hindustani music gurukul where scholars live on campus with their gurus, as in the old guru-shishya parampara.', [LEARN, E('Concerts and baithaks', 'open')]),
 ('bhatkhande', 'Bhatkhande Sanskriti Vishwavidyalaya', 'music', 'Lucknow', 'India', SA, 26.8500, 80.9500, 1926, None,
  'Founded with Vishnu Narayan Bhatkhande, who gave Hindustani music the thaat system, and long the home of Lucknow Kathak.', [LEARN]),
 ('gandharva', 'Gandharva Mahavidyalaya', 'music', 'New Delhi', 'India', SA, 28.6330, 77.2380, 1939, None,
  'Carries on the school Vishnu Digambar Paluskar opened in Lahore in 1901 to bring classical music out of the courts and to everyone.', [LEARN, E('Vishnu Digambar Jayanti Sangeet Samaroh', 'festival', 8)]),
 ('gurukul-kangri', 'Gurukul Kangri', 'gurukul', 'Haridwar', 'India', SA, 29.9200, 78.1200, 1902, 'https://gkv.ac.in',
  'Started by Swami Shraddhanand on the Ganga as a modern gurukul, teaching Vedic learning next to science; now a university.', [LEARN, VISIT]),
 ('kala-bhavana', 'Kala Bhavana, Visva-Bharati', 'painting', 'Santiniketan', 'India', SA, 23.6800, 87.6800, 1919, 'https://visvabharati.ac.in',
  'Tagore’s school of art, where Nandalal Bose taught classes under the trees and the campus itself became the gallery.', [E('Basanta Utsav, the spring festival', 'festival', 3), E('Poush Mela', 'festival', 12), LEARN]),
 ('mamallapuram', 'Government College of Architecture and Sculpture', 'building', 'Mamallapuram', 'India', SA, 12.6200, 80.1900, 1957, None,
  'Teaches temple architecture and stone, bronze and wood sculpture by the Shilpa Shastras, a short walk from the Pallava shore temples.', [LEARN]),
 ('cvn-kalari', 'CVN Kalari', 'martial', 'Thiruvananthapuram', 'India', SA, 8.4825, 76.9460, None, None,
  'A kalari of Kerala’s martial art Kalaripayattu near the East Fort, with a sunken training floor and a shrine to the guardian goddess.', [E('Morning training open to watch', 'open'), SHORT]),
 ('somaiya', 'Somaiya Kala Vidya', 'craft', 'Adipur', 'India', SA, 23.0700, 70.0900, 2014, 'https://www.somaiya-kalavidya.org',
  'A design school for hereditary artisans of Kutch: weavers, block printers and embroiderers learn design and markets to grow their own traditions.', [LEARN, E('Graduation shows', 'exhibition')]),
 ('iicd', 'Indian Institute of Crafts and Design', 'craft', 'Jaipur', 'India', SA, 26.8300, 75.8200, 1995, 'https://www.iicd.ac.in',
  'A craft-first design school where students work with clusters of potters, weavers, jewellers and woodworkers across Rajasthan.', [LEARN]),
 ('norbulingka', 'Norbulingka Institute', 'painting', 'Dharamshala', 'India', SA, 32.2200, 76.3400, 1995, 'https://www.norbulingka.org',
  'Keeps Tibetan arts alive in exile: apprentices learn thangka painting, statue making, woodcarving and appliqué in Japanese-style gardens.', [VISIT, E('Workshops open to watch the artists', 'open')]),
 ('tipa', 'Tibetan Institute of Performing Arts', 'music', 'McLeod Ganj', 'India', SA, 32.2450, 76.3200, 1959, 'https://tibetanarts.org',
  'Founded by the Dalai Lama in the first year of exile to keep Tibetan opera, folk music and dance alive.', [E('Shoton, the Tibetan opera festival', 'festival', 3), LEARN]),
 ('zorig', 'National Institute for Zorig Chusum', 'craft', 'Thimphu', 'Bhutan', SA, 27.4800, 89.6400, 1971, None,
  'Teaches the thirteen traditional arts of Bhutan, from painting and sculpture to weaving, embroidery and blacksmithing.', [VISIT]),
 ('chitrasena', 'Chitrasena Dance Company', 'dance', 'Colombo', 'Sri Lanka', SA, 6.9000, 79.8600, 1944, None,
  'Sri Lanka’s first dance school for Kandyan dance outside the temple and village traditions, founded by Chitrasena.', [LEARN, SHOWS]),
 ('chhayanaut', 'Chhayanaut', 'music', 'Dhaka', 'Bangladesh', SA, 23.7400, 90.3800, 1961, 'https://chhayanaut.org',
  'A music school born in protest at a ban on Tagore’s songs, known for greeting the Bengali new year at sunrise under the banyan of Ramna.', [E('Pohela Boishakh at Ramna Batamul', 'festival', 4), LEARN]),
 ('nca', 'National College of Arts', 'painting', 'Lahore', 'Pakistan', SA, 31.5700, 74.3100, 1875, 'https://nca.edu.pk',
  'Began as the Mayo School of Art under Lockwood Kipling; its miniature painting department revived the Mughal and Pahari traditions.', [LEARN, E('Thesis shows', 'exhibition', 6)]),
 ('tm', 'Turquoise Mountain', 'craft', 'Kabul', 'Afghanistan', SA, 34.5200, 69.1700, 2006, 'https://www.turquoisemountain.org',
  'Restored the old quarter of Murad Khani and trained a new generation in woodcarving, calligraphy, ceramics and jewellery.', [E('Crafts sold online and at exhibitions', 'online')]),
 # East and Southeast Asia
 ('shaolin', 'Shaolin Temple', 'martial', 'Dengfeng', 'China', EA, 34.5080, 112.9350, 495, None,
  'The Chan Buddhist monastery on Mount Song where Shaolin kung fu grew, with dozens of martial arts schools in the valley below.', [E('Temple and pagoda forest open to visitors', 'open'), E('Daily kung fu shows', 'open')]),
 ('jingdezhen', 'Jingdezhen Ceramic University', 'craft', 'Jingdezhen', 'China', EA, 29.3000, 117.2100, 1958, None,
  'In the porcelain capital of a thousand years, teaching throwing, glazing and blue-and-white painting next to working kilns.', [LEARN, E('Taoxichuan ceramic markets', 'open')]),
 ('gugak', 'National Gugak Center', 'music', 'Seoul', 'South Korea', EA, 37.4780, 127.0100, 1951, 'https://www.gugak.go.kr',
  'Keeps the court and folk music of Korea, with classes for children and adults and weekly performances.', [E('Saturday performances', 'open'), SHORT]),
 ('ntj-training', 'National Theatre of Japan training programme', 'theatre', 'Tokyo', 'Japan', EA, 35.6810, 139.7430, 1970, None,
  'Trains young people with no family in the profession as Kabuki actors, Bunraku puppeteers and musicians, once closed to outsiders.', [LEARN]),
 ('cla', 'Cambodian Living Arts', 'music', 'Phnom Penh', 'Cambodia', EA, 11.5600, 104.9200, 1998, 'https://www.cambodianlivingarts.org',
  'Started by Arn Chorn-Pond, a survivor of the Khmer Rouge, to find the last master musicians and pass their art to young students.', [LEARN, E('Performances in Phnom Penh', 'open')]),
 ('isi-solo', 'Institut Seni Indonesia Surakarta', 'music', 'Surakarta', 'Indonesia', EA, -7.5600, 110.8500, 1964, None,
  'In the old court city of Solo, a school of gamelan, Javanese dance, wayang puppetry and batik.', [LEARN]),
 ('bunditpatanasilpa', 'Bunditpatanasilpa Institute', 'dance', 'Bangkok', 'Thailand', EA, 13.7600, 100.4900, None, None,
  'Thailand’s school of Khon masked dance-drama, classical dance and music, by the Grand Palace.', [LEARN]),
 # Europe
 ('psta', 'The King’s Foundation School of Traditional Arts', 'painting', 'London', 'United Kingdom', EU, 51.5280, -0.0800, 2004, 'https://www.kingsfoundation.org',
  'Teaches geometry, Islamic and Indian painting, icon painting, gilding and stained glass in the traditions they come from.', [LEARN, SHORT]),
 ('west-dean', 'West Dean College of Arts and Conservation', 'craft', 'Chichester', 'United Kingdom', EU, 50.9000, -0.7800, 1971, 'https://www.westdean.ac.uk',
  'A college in a flint house on a Sussex estate teaching tapestry, clock and furniture making and conservation.', [SHORT, E('Gardens open to visitors', 'open')]),
 ('npu', 'Na Píobairí Uilleann', 'music', 'Dublin', 'Ireland', EU, 53.3540, -6.2640, 1968, 'https://pipers.ie',
  'Saved the uilleann pipes from near extinction; teaches piping and pipe making on Henrietta Street.', [LEARN, E('Recitals and sessions', 'open'), E('Archive of piping online', 'online')]),
 ('compagnons', 'Les Compagnons du Devoir', 'building', 'Paris', 'France', EU, 48.8547, 2.3622, None, 'https://www.compagnons-du-devoir.com',
  'Masons, carpenters and roofers in training travel from town to town for years, a guild apprenticeship that UNESCO lists as living heritage.', [LEARN]),
 ('stradivari', 'Istituto Antonio Stradivari', 'craft', 'Cremona', 'Italy', EU, 45.1330, 10.0250, 1938, None,
  'The violin-making school of Cremona, the town of Stradivari, where luthiers still carve by hand.', [LEARN, E('Cremona Musica and the violin-making festival', 'festival', 9)]),
 ('scuola-cuoio', 'Scuola del Cuoio', 'craft', 'Florence', 'Italy', EU, 43.7685, 11.2620, 1950, 'https://www.scuoladelcuoio.com',
  'A leather school in the old dormitory of the Santa Croce friars, opened after the war to teach orphans a trade.', [SHORT, VISIT]),
 ('heeren', 'Fundación Cristina Heeren de Arte Flamenco', 'music', 'Seville', 'Spain', EU, 37.3900, -5.9900, 1996, 'https://www.flamencoheeren.com',
  'A school of flamenco singing, guitar and dance in Triana, taught by working artists.', [LEARN, SHORT]),
 ('palekh', 'Palekh Art School', 'painting', 'Palekh', 'Russia', EU, 56.8000, 41.8600, 1928, None,
  'Icon painters of a Russian village turned to lacquer miniatures after the revolution; their school still teaches the style.', [LEARN]),
 # North America
 ('acba', 'American College of the Building Arts', 'building', 'Charleston', 'United States', NA, 32.8000, -79.9500, 2004, 'https://www.acba.edu',
  'Teaches stone carving, timber framing, plaster, ironwork and joinery to keep historic buildings in repair.', [LEARN]),
 ('campbell', 'John C. Campbell Folk School', 'craft', 'Brasstown', 'United States', NA, 35.0300, -83.9600, 1925, 'https://www.folkschool.org',
  'A folk school in the Appalachian mountains with week-long classes in blacksmithing, weaving, woodturning, music and dance.', [SHORT, E('Fall Festival', 'festival', 10)]),
 ('penland', 'Penland School of Craft', 'craft', 'Penland', 'United States', NA, 35.9300, -82.1100, 1929, 'https://penland.org',
  'Began with mountain weavers; now a residential craft school for glass, clay, metal, wood, books and textiles.', [SHORT, E('Gallery and visitors centre', 'open')]),
 # Latin America
 ('cttc', 'Centro de Textiles Tradicionales del Cusco', 'craft', 'Cusco', 'Peru', LA, -13.5196, -71.9757, 1996, 'https://www.textilescusco.org',
  'Works with Andean weaving communities to pass on backstrap weaving to the young, with weavers at work in its Cusco centre.', [VISIT, E('Weaving demonstrations daily', 'open')]),
 # Africa and the Middle East
 ('sables', 'École des Sables', 'dance', 'Toubab Dialaw', 'Senegal', AF, 14.6000, -17.1500, 1998, 'https://ecoledessables.org',
  'Germaine Acogny’s international centre for traditional and contemporary African dances, with studios floored with sand.', [LEARN, SHORT]),
 ('aat-casa', 'Académie des Arts Traditionnels', 'building', 'Casablanca', 'Morocco', AF, 33.6086, -7.6327, 2012, None,
  'Beside the Hassan II Mosque, teaching zellige tilework, carved plaster, painted wood and calligraphy that built it.', [LEARN]),
]

GOV = {'kathak-kendra', 'jnmda', 'seraikela', 'bhatkhande', 'kala-bhavana', 'mamallapuram', 'zorig', 'nca', 'jingdezhen', 'gugak', 'ntj-training', 'isi-solo',
       'bunditpatanasilpa', 'stradivari', 'palekh', 'kalamandalam', 'gurukul-kangri', 'kuchipudi', 'aat-casa'}

DAYS = [
 E('World Theatre Day (27 March)', 'day', 3),
 E('International Dance Day (29 April)', 'day', 4),
 E('World Crafts Day (10 June)', 'day', 6),
 E('World Music Day (21 June)', 'day', 6),
 E('Guru Purnima, the day to honour one’s teacher', 'day', 7),
 E('National Handloom Day in India (7 August)', 'day', 8),
 E('Teachers’ Day in India (5 September)', 'day', 9),
]

# One thing a visitor would not expect: shown on the Treasures deck, School of the day and the back of each card.
TREASURE = {
    'shaolin': 'A forest of more than 200 brick and stone pagodas, the tombs of its abbots and monks.',
    'kalamandalam': 'A koothambalam, a temple theatre built in the old Kerala style, on its campus.',
    'zorig': 'Classes in all thirteen traditional arts of Bhutan under one roof.',
    'tm': 'Its own neighbourhood: Murad Khani, the old Kabul quarter its students helped rebuild.',
    'kala-bhavana': 'Murals by Benode Behari Mukherjee and open-air sculptures by Ramkinkar Baij across the campus.',
    'sables': 'Its name: the dance studios have floors of sand.',
    'chhayanaut': 'A sunrise concert for the Bengali new year every April, since 1967.',
    'compagnons': 'The Tour de France: young craftsmen move to a new town every year for their training.',
}

APPROX = {'compagnons': 'country'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'gurukuls': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'schools', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/gurukuls.json')
