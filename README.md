# Matemātikas uzdevumu ģenerators

12. klases programmēšanas projekts. Mērķis ir palīdzēt 9. klases matemātikas skolotājam sagatavot divus līdzvērtīgus uzdevumus pēc viena eksāmena parauga.

Šajā posmā darbojas **K1 “Izvēlēties eksāmena paraugu”**. Izvēlnes punkti 2 un 3 ir rezervēti nākamajiem posmiem. Tie pašlaik tikai paziņo, ka funkcija vēl nav pieejama.

## Palaišana

Windows 11 datorā ar Python 3.11 atver projekta mapi komandrindā un izpildi

```powershell
py -3.11 main.py
```

Var izmantot arī `python main.py`, ja komanda `python` palaiž Python 3.11. Papildu bibliotēkas un interneta savienojums nav vajadzīgi.

## Demonstrācija skolotājam

1. Ievadi `1` un nospied Enter, lai atvērtu paraugu sarakstu.
2. Ievadi `1` un nospied Enter, lai izvēlētos pirmo rindu. Programma apstiprina “Izvēlēts 2023. gada eksāmena 1. daļas 27.3. uzdevums.”
3. Vēlreiz ievadi `1`. Kad programma prasa parauga numuru, ievadi `abc`. Parādās “Ievadiet parauga numuru no saraksta!” Iepriekšējā izvēle paliek atmiņā.
4. Izvēlies `1` un tad `3`, lai nomainītu paraugu pret 2024. gada uzdevumu.
5. Galvenajā izvēlnē ievadi `0`, lai beigtu darbu. Sesiju failā nesaglabā.

## Kā darbojas K1

- [dati.py](dati.py) glabā paraugus sarakstā `PARAUGI`. Katra parauga vārdnīcā ir tēma, prasme, šablons, formulas ID, ierobežojumi, oriģinālie skaitļi un sagatavotie komplekti.
- Failā [main.py](main.py) funkcija `main()` izveido sesijas vārdnīcu vienu reizi pirms izvēlnes cikla. Tāpēc aktīvā izvēle saglabājas, kad izvēlne parādās atkārtoti.
- `izveleties_paraugu()` numurē rindas no 1. Vārdnīcā `rindas` katram redzamajam numuram atbilst viens paraugs. Piemēram, `rindas["1"]` dod 2023. gada paraugu. Ja numura vārdnīcā nav, programma parāda kļūdas paziņojumu.
- `derigs_paraugs()` sameklē gadu, daļu un uzdevuma numuru vietējā avotu tabulā. Tā pārbauda prasmes aprakstu, formulas atbilstību un šablona laukus. Piemēram, procentu uzdevumam vajag gan `{a}`, gan `{b}`. PDF saites lietotājs var atvērt patstāvīgi.
- Kļūdas gadījumā `return` pārtrauc K1 pirms sesijas maiņas. Pēc sekmīgas pārbaudes saglabā izvēlēto paraugu un iztukšo uzdevumu un atbilžu sarakstus. Tas attiecas arī uz atkārtotu tās pašas rindas izvēli.

## Paraugu avoti

VIAA publicētās 9. klases matemātikas eksāmenu darba lapas. Šabloni ir projekta vajadzībām pielāgoti formulējumi. Tabulā norādīti oriģinālie dati, bet kodā pievienotie jaunie skaitļu komplekti ir demonstrācijas dati.

| Rinda | Eksāmens un uzdevums | Prasme un oriģinālie dati |
| --- | --- | --- |
| 1 | [2023, 1. daļa, 27.3., 8. lpp.](https://www.viaa.gov.lv/lv/media/22476/download?attachment=#page=8) | Noteikt procentuālo pieaugumu no 100 līdz 132 m³. |
| 2 | [2022, 1. daļa, 15., 2. lpp.](https://www.viaa.gov.lv/lv/media/22797/download?attachment=#page=2) | Sadalīt 9 − a² reizinātājos. Šablonā mainīgais ir x. |
| 3 | [2024, 1. daļa, 6.1., 3. lpp.](https://www.viaa.gov.lv/lv/media/22431/download?attachment=#page=3) | Noteikt diferenci, ja pirmie divi locekļi ir 7 un 12. |
| 4 | [2025, 1. daļa, 5.2., 3. lpp.](https://www.viaa.gov.lv/lv/media/44481/download?attachment=#page=3) | Noteikt ceturto locekli, ja pirmais ir 3 un diference ir 2. |

[2021. gada diagnosticējošais darbs](https://www.viaa.gov.lv/lv/media/22995/download?attachment=) ir papildu materiāls. K1 sarakstā ir tikai eksāmenu uzdevumi.

## Pārbaudes

[Specifikācijas](docs/PPS_Eksamena_paraugi.docx) 4.1. sadaļā aprakstīta K1, bet 8.2. sadaļā doti pieņemšanas scenāriji. Lai palaistu [automātiskos testus](test_main.py), izpildi

```powershell
py -3.11 -m unittest -v
```

| PPS tests | Pārbaudītā daļa |
| --- | --- |
| T1 | Saraksts, apstiprinājums, izvēlētā parauga dati un tukša sesija pirms izvēles. |
| T2 | Kļūdaina komanda, tukša ievade, teksts un numuri ārpus saraksta. |
| T3 | Trūkstoši lauki, nepazīstams avots, nederīgs šablons vai formula. |
| T8 | Atkārtota tā paša parauga izvēle un pāreja uz citu paraugu iztīra vecos datus. |
| T9 | K1 darbojas, ja testa laikā ir bloķēta tīkla savienojuma izveide. |

Pārbaudīts ar Python 3.11.9. Visi 10 automātiskie testi izpildīti sekmīgi. T2, T3 un T8 pārbaudēs iepriekšējos uzdevumus un atbildes ievieto tieši testa sesijā. Pilnu T1–T10 pieņemšanas ciklu varēs izpildīt pēc K2 un K3 izstrādes.
