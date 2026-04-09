Sistem Banke
Ky është një aplikacion konsolë për menaxhimin e llogarive bankare, i ndërtuar në Python. Ai simulon funksionalitetet bazë të një banke, duke përfshirë: krijimin e llogarive, depozitimin dhe tërheqjen e parave, transferimet midis llogarive, dhe shfaqjen e bilanceve.

Projekt i ndërtuar me konceptet e programimit të orientuar nga objektet (OOP), duke përdorur klasat abstrakte, trashëgimi dhe polimorfizëm.

Funksionalitetet Kryesore
🏦 Shto llogari kursimi ose llogari rrjedhëse
💵 Tërhiq para nga llogaria
💳 Depozito para në llogari
🔄 Transfero para midis llogarive
📊 Shfaq llogaritë dhe bilancet e tyre
🖥️ Log i veprimeve në konsolë
Struktura e Projektit
TransactionLogger – klasë abstrakte për regjistrimin e veprimeve
ConsoleLogger – implementim i logger-it në konsolë
Account – klasë bazë për llogaritë bankare
SavingsAccount – llogari kursimi me interes
CheckingAccount – llogari rrjedhëse me limit overdraft
Bank – menaxhon të gjitha llogaritë dhe transferimet
Funksione për interaktivitetin në menu: shto_llogari, terhiq_para, depozito_para, shfaq_llogaritë, transfero_para, menu
Si ta përdorësh
Sigurohu që të kesh Python 3 të instaluar
Ruaj kodin në një file, p.sh.:
bank_app.py
Ekzekuto programin:
python bank_app.py
Ndiq udhëzimet në menunë e bankës për të përdorur funksionalitetet