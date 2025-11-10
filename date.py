import re
islam = 'https://www.washingtonpost.com/news/football-insider/wp/2016/09/02/odell-beckhams-fame-rests-on'
match = re.match(r'.*wp/(\d{4})/(\d{2})/(\d{2})',islam)
if match:
    year,month,day = match.groups()
    print('year:',year)
    print('month:',month)
    print('day:',day)
else:
    print('no date found in islam')