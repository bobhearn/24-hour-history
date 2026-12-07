# IAU 24-hour record history. Fields: sex, cat ('overall' or age group), km, athlete, nat, dob, start (YYYY-MM-DD or YYYY), place, surface, status, note
# status: IAU = listed in IAU's tables; WB = world best before IAU's tables (DUV, or iRunFar for the earliest)
A = {}  # athlete -> (name, nat, dob)
def ath(k, name, nat, dob=''): A[k] = (name, nat, dob)
M = []
def m(sex, cats, km, a, start, place, surface='', status='IAU', note=''):
    M.append(dict(sex=sex, cats=cats, km=km, a=a, start=start, place=place, surface=surface, status=status, note=note))

IAU = 'IAU tables'
# ---------------- women ----------------
ath('hutchison', 'Hutchison, Mavis', 'RSA', '1924-11-25')
ath('schwam', 'Schwam, Marcy', 'USA', '1953-02-11')
ath('trapp', 'Trapp, Sue Ellen', 'USA', '1946-04-03')
ath('medaglia', 'Medaglia, Sue', 'USA', '1935')
ath('fitzgerald', 'Fitzgerald, Lynn', 'GBR', '1947')
ath('paulcox', 'Paul-Cox, Rosalind', 'GBR', '1959')
ath('robinson', 'Adams-Robinson, Eleanor', 'GBR', '1947-11-20')
ath('walker', 'Walker, Hilary', 'GBR', '1953')
ath('lomsky', 'Lomsky, Sigrid', 'GER', '1942-01-16')
ath('sidorenkova', 'Sidorenkova, Elena', 'RUS', '1966-10-02')
ath('berces', 'Berces, Edit', 'HUN', '1964-05-16')
ath('kudo', 'Kudo, Mami', 'JPN', '1964-07-17')
ath('bereznowska', 'Bereznowska, Patrycja', 'POL', '1975-10-17')
ath('herron', 'Herron, Camille', 'USA', '1981-12-25')
ath('nakata', 'Nakata, Miho', 'JPN', '1989-04-24')
ath('webster', 'Webster, Sarah', 'GBR', '1979-04-25')
ath('ranson', 'Ranson, Holly', 'AUS', '1988-11-19')
ath('inagaki', 'Inagaki, Sumie', 'JPN', '1966-04-06')
ath('paltseva', 'Paltseva, Rimma', 'RUS', '1948-10-10')
ath('esnaola', 'Esnaola Agesta, Eva', 'ESP', '1960-11-23')
ath('dahl', 'Dahl, Marianne', 'GER', '1943-10-29')
ath('young-s', 'Young, Shirley', 'AUS', '1929-12-24')
ath('brown-s', 'Brown, Sandra', 'GBR', '1949-04-01')
ath('dinges', 'Dinges, Ursula', 'GER', '1940-04-14')
ath('bauer', 'Bauer, Edda', 'GER', '1944-07-14')
ath('macklow', 'Macklow, Barbara', 'USA', '1934-04-30')

WB = 'WB'
DUVN = 'World best from the DUV database, before IAU kept 24-hour tables'
m('W', ['overall'], 171.263, 'hutchison', '1971-08-27', 'Johannesburg, RSA', 'track', WB, DUVN)
m('W', ['overall'], 182.937, 'schwam', '1979-08-17', 'Woodside, CA, USA', 'track', WB, DUVN)
m('W', ['overall'], 198.491, 'trapp', '1980-02-29', 'Miami, FL, USA', 'track', WB, DUVN)
m('W', ['overall'], 203.462, 'medaglia', '1981-09-26', 'Greenwich, CT, USA', 'track', WB, DUVN)
m('W', ['overall'], 214.902, 'fitzgerald', '1982-05-22', 'Gloucester, GBR', 'track', WB, DUVN)
m('W', ['overall'], 216.648, 'paulcox', '1982-08-22', 'Nottingham, GBR', 'track', WB, DUVN)
m('W', ['overall'], 222.800, 'robinson', '1985-08-04', 'Nottingham, GBR', 'track', WB, DUVN)
m('W', ['overall'], 227.261, 'robinson', '1987-02-14', 'Milton Keynes, GBR', 'indoor', WB, DUVN)
m('W', ['overall'], 230.618, 'walker', '1987-05-23', 'Feltham, GBR', '', WB, DUVN)
m('W', ['overall'], 236.453, 'walker', '1988-08-27', 'Preston, GBR', '', WB, DUVN)
m('W', ['overall'], 240.169, 'robinson', '1989-08-19', 'Melbourne, AUS', 'track', WB, DUVN)
m('W', ['overall', '50'], 243.657, 'lomsky', '1993-05-01', 'Basel, SUI', 'road')
m('W', ['overall'], 248.901, 'sidorenkova', '1996-02-19', 'Podolsk, RUS', 'indoor', WB, DUVN)
m('W', ['overall', '35'], 250.106, 'berces', '2002-09-21', 'San Giovanni Lupatoto, ITA', 'track')
m('W', ['overall', '45'], 254.425, 'kudo', '2009-12-12', 'Taipei, TPE', 'track')
m('W', ['overall', '45'], 255.303, 'kudo', '2011-12-10', 'Taipei, TPE', 'track')
m('W', ['overall', '40'], 259.990, 'bereznowska', '2017-07-01', 'Belfast, GBR')
m('W', ['overall', '35'], 262.193, 'herron', '2018-12-08', 'Phoenix, AZ, USA')
m('W', ['overall', '35'], 270.116, 'herron', '2019-10-26', 'Albi, FRA')
m('W', ['overall'], 270.363, 'nakata', '2023-12-02', 'Taipei, TPE')
m('W', ['overall', '45'], 278.621, 'webster', '2025-10-18', 'Albi, FRA')
m('W', ['35'], 274.172, 'ranson', '2025-10-18', 'Albi, FRA')
m('W', ['40'], 241.426, 'inagaki', '2010-01-30', 'Espoo, FIN', 'indoor')
m('W', ['40'], 263.004, 'herron', '2024-11-30', 'Taipei, TPE')
m('W', ['45'], 263.178, 'bereznowska', '2024-05-11', 'Pabianice, POL')
m('W', ['55'], 214.586, 'paltseva', '2004-09-04', 'Yoshkar-Ola, RUS', 'road')
m('W', ['55'], 217.811, 'esnaola', '2016-12-17', 'Barcelona, ESP')
m('W', ['60'], 195.975, 'dahl', '2004-05-22', 'Hamburg, GER', 'road')
m('W', ['60'], 216.455, 'esnaola', '2022-09-17', 'Verona, ITA')
m('W', ['65'], 176.519, 'dahl', '2009-06-20', 'Stadtoldendorf, GER', 'road')
m('W', ['65'], 195.498, 'paltseva', '2015-04-11', 'Turin, ITA')
m('W', ['70'], 176.461, 'young-s', '2002', 'East Burwood, AUS', 'track')
m('W', ['70'], 182.620, 'brown-s', '2019-06-22', 'Belfast, GBR')
m('W', ['75'], 122.198, 'dinges', '2015-04-25', 'Iserlohn, GER')
m('W', ['75'], 123.543, 'dinges', '2017-04-29', 'Iserlohn, GER')
m('W', ['75'], 130.676, 'bauer', '2019-08-25', 'Bottrop, GER')
m('W', ['75'], 133.282, 'bauer', '2023-12-16', 'Barcelona, ESP')
m('W', ['75'], 145.551, 'brown-s', '2024-10-25', 'Brugg, SUI')
m('W', ['80'], 91.233, 'macklow', '2016-12-31', 'Phoenix, AZ, USA', '', 'IAU', 'Split in a 48-hour race')
m('W', ['80'], 131.574, 'dinges', '2021-07-03', 'Bad Blumau, AUT')
m('W', ['85'], 103.434, 'dinges', '2025-06-07', 'Gotha, GER')

# ---------------- men ----------------
ath('rowell', 'Rowell, Charles', 'GBR', '')
ath('newton', 'Newton, Arthur', 'RSA', '1883-05-20')
ath('hayward', 'Hayward, Wally', 'RSA', '1908-07-10')
ath('bentley', 'Bentley, Ron', 'GBR', '1930')
ath('barner', 'Barner, Park', 'USA', '1944-01-13')
ath('zabalo', 'Zabalo, Ramon', 'FRA', '1947-11-18')
ath('boussiquet', 'Boussiquet, Jean-Gilles', 'FRA', '1944-07-26')
ath('dowdle', 'Dowdle, Dave', 'GBR', '1954')
ath('gaudin', 'Gaudin, Bernard', 'FRA', '1949-09-18')
ath('kouros', 'Kouros, Yiannis', 'GRE', '1956-02-13')
ath('sorokin', 'Sorokin, Aleksandr', 'LTU', '1981-09-30')
ath('rudolf', 'Rudolf, Tamas', 'HUN', '1979-12-12')
ath('visintini', 'Visintini, Marco', 'ITA', '1976-09-15')
ath('ohler', 'Ohler, Michael', 'GER', '1969-07-02')
ath('brunner', 'Brunner, Radek', 'CZE', '1974-12-05')
ath('cooper', 'Cooper, Dave', 'GBR', '1934-10-14')
ath('kruglikov', 'Kruglikov, Anatoliy', 'RUS', '1957-10-09')
ath('delasheras', 'de las Heras, Nicolás', 'ESP', '1964-12-26')
ath('courtillon', 'Courtillon, Max', 'FRA', '1927-01-11')
ath('mainix-c', 'Mainix, Christian', 'FRA', '1939-04-19')
ath('vuillemenot', 'Vuillemenot, Roland', 'FRA', '1946-08-21')
ath('morel', 'Morel, Michel', 'FRA', '1950-11-04')
ath('oliver', 'Oliver, Geoffrey', 'GBR', '1933-08-08')
ath('fanshawe', 'Fanshawe, John', 'GBR', '1946-01-29')
ath('miskin', 'Miskin, Stan', 'AUS', '1925-07-31')
ath('pelander', 'Pelander, Bo', 'SWE', '1943-06-06')
ath('stocker', 'Stöcker, Werner', 'GER', '1939-11-11')

IRF = 'World best from iRunFar’s history of the 24-hour records (Adrian Stott, 2023); not in the DUV database'
m('M', ['overall'], 241.402, 'rowell', '1882', 'New York, USA (first day of a six-day race)', 'indoor', WB, IRF)
m('M', ['overall'], 245.113, 'newton', '1931-04-04', 'Hamilton, ON, CAN', 'track', WB, DUVN)
m('M', ['overall'], 256.400, 'hayward', '1953-11-20', 'London (Motspur Park), GBR', 'track', WB, DUVN)
m('M', ['overall'], 259.603, 'bentley', '1973-11-03', 'Walton-on-Thames, GBR', 'track', WB, DUVN)
m('M', ['overall'], 261.204, 'barner', '1979-06-01', 'Huntington Beach, CA, USA', 'track', WB, DUVN)
m('M', ['overall'], 261.672, 'zabalo', '1980-04-26', 'Toulouse, FRA', 'track', WB, DUVN)
m('M', ['overall'], 264.108, 'boussiquet', '1980-10-11', 'Blackburn, GBR', 'track', WB, DUVN)
m('M', ['overall'], 272.624, 'boussiquet', '1981-05-02', 'Lausanne, SUI', 'track', WB, DUVN)
m('M', ['overall'], 274.480, 'dowdle', '1982-05-22', 'Gloucester, GBR', 'track', WB, DUVN)
m('M', ['overall'], 274.715, 'gaudin', '1982-11-13', 'Niort, FRA', '', WB, DUVN)
m('M', ['overall'], 284.853, 'kouros', '1984-11-07', 'New York, USA', 'road', WB, DUVN)
m('M', ['overall'], 286.463, 'kouros', '1985-09-27', 'New York, USA', 'road', WB, DUVN)
m('M', ['overall'], 294.504, 'kouros', '1996-04-13', 'Coburg, AUS', 'track', WB, DUVN)
m('M', ['overall', '40'], 303.506, 'kouros', '1997-10-04', 'Adelaide, AUS', 'track')
m('M', ['overall', '35'], 309.399, 'sorokin', '2021-08-28', 'Pabianice, POL', '', 'IAU', 'IAU’s tables show 309.339, a typo; DUV and the race results have 309.399')
m('M', ['overall', '40'], 319.614, 'sorokin', '2022-09-17', 'Verona, ITA')
m('M', ['35'], 255.375, 'rudolf', '2017-07-01', 'Belfast, GBR')
m('M', ['45'], 284.070, 'kouros', '2002-03-02', 'Taipei, TPE', 'track')
m('M', ['45'], 288.437, 'visintini', '2022-09-17', 'Verona, ITA')
m('M', ['50'], 266.596, 'kouros', '2008-05-23', 'Rønne, DEN', 'road')
m('M', ['50'], 267.782, 'ohler', '2022-09-17', 'Verona, ITA')
m('M', ['50'], 271.182, 'brunner', '2025-10-18', 'Albi, FRA')
m('M', ['55'], 250.067, 'cooper', '1990-08-17', 'Elze, GER', 'road')
m('M', ['55'], 257.040, 'kruglikov', '2013-05-11', 'Steenbergen, NED', 'road')
m('M', ['55'], 261.649, 'delasheras', '2022-09-17', 'Verona, ITA')
m('M', ['60'], 240.790, 'courtillon', '1990-02-03', 'Milton Keynes, GBR', 'indoor')
m('M', ['60'], 256.213, 'delasheras', '2025-10-18', 'Albi, FRA')
m('M', ['65'], 217.532, 'mainix-c', '2004-10-16', 'Saint-Doulchard, FRA', 'road')
m('M', ['70'], 193.725, 'courtillon', '1997-05-03', 'Basel, SUI', 'road')
m('M', ['70'], 201.087, 'vuillemenot', '2016-10-21', 'Albi, FRA')
m('M', ['70'], 205.938, 'morel', '2021-08-28', "Villenave-d'Ornon, FRA")
m('M', ['75'], 178.898, 'oliver', '2009-10-17', 'London (Tooting Bec), GBR', 'track')
m('M', ['75'], 180.056, 'fanshawe', '2021-08-28', 'Gloucester, GBR')
m('M', ['80'], 139.410, 'miskin', '2006-04-22', 'Coburg, AUS', 'track')
m('M', ['80'], 152.295, 'oliver', '2013-09-21', 'London (Tooting Bec), GBR', 'track')
m('M', ['80'], 160.745, 'oliver', '2014-09-20', 'London (Tooting Bec), GBR', 'track')
m('M', ['80'], 161.869, 'pelander', '2024-04-28', 'Växjö, SWE')
m('M', ['85'], 124.406, 'oliver', '2018-09-22', 'London (Tooting Bec), GBR', 'track')
m('M', ['85'], 142.045, 'stocker', '2025-06-07', 'Gotha, GER')

# surfaces from DUV for marks after IAU stopped giving them
SURF = {16: 'road', 17: 'track', 18: 'road', 19: 'road', 20: 'road', 21: 'road', 23: 'track', 24: 'road', 26: 'track', 28: 'road', 30: 'road', 32: 'road', 34: 'road', 35: 'road', 36: 'track', 37: 'road', 39: 'road', 55: 'road', 56: 'road', 59: 'road', 61: 'road', 62: 'road', 65: 'road', 67: 'road', 70: 'road', 71: 'road', 73: 'track', 77: 'road', 79: 'road'}
for _i, _s in SURF.items():
    if not M[_i]["surface"]: M[_i]["surface"] = _s
M[37]["note"] = "DUV has 144.894 km for this race"

# Where IAU's tables and DUV disagree on a date of birth or race date, we use DUV's.
# DUV runner IDs (statistik.d-u-v.org), matched by the record mark or date of birth
DUV = {
    'hutchison': '1355553', 'schwam': '98822', 'trapp': '15137', 'medaglia': '232776', 'fitzgerald': '113470',
    'paulcox': '187829', 'robinson': '67092', 'walker': '59635', 'lomsky': '1530', 'sidorenkova': '16171',
    'berces': '5752', 'kudo': '34191', 'bereznowska': '438357', 'herron': '406224', 'nakata': '730597',
    'webster': '1861608', 'ranson': '116696', 'inagaki': '5387', 'paltseva': '5528', 'esnaola': '44625',
    'dahl': '363', 'young-s': '15329', 'brown-s': '5549', 'dinges': '7056', 'bauer': '197290', 'macklow': '59413',
    'newton': '1386396', 'hayward': '792580', 'bentley': '279656', 'barner': '193809', 'zabalo': '104021',
    'boussiquet': '5394', 'dowdle': '113464', 'gaudin': '78141', 'kouros': '17130 950127', 'sorokin': '439692',
    'rudolf': '164148', 'visintini': '428888', 'ohler': '435981', 'brunner': '59644', 'cooper': '29138',
    'kruglikov': '5490', 'delasheras': '198088', 'courtillon': '18101', 'mainix-c': '11359',
    'vuillemenot': '12457', 'morel': '976048', 'oliver': '5136', 'fanshawe': '567584', 'miskin': '15056',
    'pelander': '16842', 'stocker': '107789',
}
for _m in M:
    if _m['a'] == 'cooper':
        _m['note'] = 'IAU’s tables date this race September 1990; DUV has August'


# DUV event (race results) for each mark, keyed by athlete and start date
EVENTS = {
    ('hutchison', '1971-08-27'): '68606',
    ('schwam', '1979-08-17'): '74063',
    ('trapp', '1980-02-29'): '81674',
    ('medaglia', '1981-09-26'): '67104',
    ('fitzgerald', '1982-05-22'): '49551',
    ('paulcox', '1982-08-22'): '73130',
    ('robinson', '1985-08-04'): '68896',
    ('robinson', '1987-02-14'): '41098',
    ('walker', '1987-05-23'): '72839',
    ('walker', '1988-08-27'): '69923',
    ('robinson', '1989-08-19'): '41125',
    ('lomsky', '1993-05-01'): '6794',
    ('sidorenkova', '1996-02-19'): '44130',
    ('berces', '2002-09-21'): '5425',
    ('kudo', '2009-12-12'): '3784',
    ('kudo', '2011-12-10'): '12678',
    ('bereznowska', '2017-07-01'): '34866',
    ('herron', '2018-12-08'): '49359',
    ('herron', '2019-10-26'): '52840',
    ('nakata', '2023-12-02'): '97462',
    ('webster', '2025-10-18'): '119448',
    ('ranson', '2025-10-18'): '119984',
    ('inagaki', '2010-01-30'): '4032',
    ('herron', '2024-11-30'): '113821',
    ('bereznowska', '2024-05-11'): '107395',
    ('paltseva', '2004-09-04'): '4539',
    ('esnaola', '2016-12-17'): '35179',
    ('dahl', '2004-05-22'): '2557',
    ('esnaola', '2022-09-17'): '82091',
    ('dahl', '2009-06-20'): '1900',
    ('paltseva', '2015-04-11'): '26912',
    ('brown-s', '2019-06-22'): '53260',
    ('dinges', '2015-04-25'): '23554',
    ('dinges', '2017-04-29'): '37040',
    ('bauer', '2019-08-25'): '51648',
    ('bauer', '2023-12-16'): '98635',
    ('brown-s', '2024-10-25'): '137825',
    ('macklow', '2016-12-31'): '33541',
    ('dinges', '2021-07-03'): '78330',
    ('dinges', '2025-06-07'): '111819',
    ('newton', '1931-04-04'): '70447',
    ('hayward', '1953-11-20'): '32834',
    ('bentley', '1973-11-03'): '49776',
    ('barner', '1979-06-01'): '70539',
    ('zabalo', '1980-04-26'): '70540',
    ('boussiquet', '1980-10-11'): '49765',
    ('boussiquet', '1981-05-02'): '49769',
    ('dowdle', '1982-05-22'): '49551',
    ('gaudin', '1982-11-13'): '2018',
    ('kouros', '1984-11-07'): '67119',
    ('kouros', '1985-09-27'): '67123',
    ('kouros', '1996-04-13'): '41061',
    ('kouros', '1997-10-04'): '14013',
    ('sorokin', '2021-08-28'): '78491',
    ('sorokin', '2022-09-17'): '82091',
    ('rudolf', '2017-07-01'): '34866',
    ('kouros', '2002-03-02'): '6132',
    ('visintini', '2022-09-17'): '82091',
    ('kouros', '2008-05-23'): '1851',
    ('ohler', '2022-09-17'): '82091',
    ('brunner', '2025-10-18'): '119984',
    ('cooper', '1990-08-17'): '2065',
    ('kruglikov', '2013-05-11'): '18832',
    ('delasheras', '2022-09-17'): '82091',
    ('courtillon', '1990-02-03'): '6878',
    ('delasheras', '2025-10-18'): '119448',
    ('mainix-c', '2004-10-16'): '21750',
    ('courtillon', '1997-05-03'): '2570',
    ('vuillemenot', '2016-10-21'): '33417',
    ('morel', '2021-08-28'): '72213',
    ('oliver', '2009-10-17'): '3574',
    ('fanshawe', '2021-08-28'): '73714',
    ('miskin', '2006-04-22'): '81018',
    ('oliver', '2013-09-21'): '16340',
    ('oliver', '2014-09-20'): '20822',
    ('pelander', '2024-04-28'): '100778',
    ('oliver', '2018-09-22'): '44830',
    ('stocker', '2025-06-07'): '111819',
}
for _m in M:
    _m["event"] = EVENTS.get((_m["a"], _m["start"]), "")
