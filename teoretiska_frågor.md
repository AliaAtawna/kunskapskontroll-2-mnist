# Kunskapskontroll 2 – Teoretiska frågor

## 1. Tre grundläggande delar i ett objekt i Python
Alla objekt har:
- **Identitet**: var objektet ligger i minnet (kan ses via `id()`).
- **Typ**: vilken typ/klass objektet är, vilket styr tillåtna operationer (`type()`).
- **Värde**: innehållet/datan som objektet representerar.

## 2. Mutabla vs immutabla objekt
- **Mutabla objekt** kan ändras efter skapande (t.ex. `list`, `dict`, `set`).
- **Immutabla objekt** kan inte ändras; en “ändring” skapar ett nytt objekt (t.ex. `int`, `float`, `str`, `tuple`).

## 3. Vad är ett set och skillnader mot listor?
Ett set är en osorterad samling av **unika** värden (inga dubbletter). En viktig fördel är att medlemskontroll ofta är snabb.
**Praktiskt exempel:** kontrollera om ett ID redan finns i en stor samling → `set` är ofta mer effektivt än `list`.

## 4. Vad är en loop och när används den?
En loop upprepar kod flera gånger, t.ex. när man itererar över element i en lista eller när man vill köra ett block tills ett villkor uppfylls (`for`/`while`).

## 5. Vad är en klass och vad är en instans?
En **klass** är en mall/ritning för objekt. En **instans** är ett konkret objekt skapat från klassen och har egna attributvärden.

## 6. Vad är en funktion och varför använder man dem?
Funktioner kapslar återanvändbar logik, gör koden tydligare och lättare att testa.
- En funktion med returvärde skickar tillbaka ett resultat med `return`.
- En funktion utan returvärde utför en handling och returnerar normalt `None`.

## 7. Parameter vs argument
- **Parameter**: variabeln i funktionsdefinitionen.
- **Argument**: värdet som skickas in när funktionen anropas.

## 8. Skillnad mellan R och Python
R är starkt fokuserat på statistik och analys. Python är mer generellt och används både för data/ML och för applikationsutveckling. Python används ofta i produktion tack vare brett ekosystem och flexibilitet.

## 9. Träning, validering och test – vad används de till?
- **Träningsdata**: används för att lära modellen mönster.
- **Valideringsdata**: används för modellval och hyperparameterjustering.
- **Testdata**: används sist för en opartisk utvärdering av den valda modellen.

## 10. Modellval utan explicit valideringsdataset
Om man bara har träning och test bör man använda korsvalidering på träningsdata för att jämföra modeller (t.ex. med `GridSearchCV`). Testdatan sparas till slutet.

## 11. Vad är ett regressionsproblem?
Regression innebär att förutsäga ett kontinuerligt numeriskt värde.
Exempel: linjär regression, lasso/ridge, random forest regressor.
Tillämpningar: prisprognoser, efterfrågan, temperatur, restider.

## 12. Tolkning av RMSE
RMSE är roten ur medelkvadratiskt fel och mäter genomsnittlig prediktionsavvikelse i samma enhet som målvariabeln. Lägre RMSE innebär normalt bättre modell.

## 13. Vad är ett klassificeringsproblem?
Klassificering innebär att förutsäga en kategori/klass.
Exempel: logistisk regression, SVM, random forest, kNN.
Tillämpningar: spamfilter, diagnosklassificering, bildigenkänning.

## 14. Vad är en confusion matrix?
En confusion matrix sammanfattar hur en klassificeringsmodell presterar genom att jämföra sanna etiketter med prediktioner (antal per klass och felklassificeringar).

## 15. Vad är K-means?
K-means är en osupervised klustringsalgoritm som delar upp data i *k* kluster genom att minimera avstånd inom kluster.
Exempel: kundsegmentering baserat på beteende.

## 16. Ordinal encoding, one-hot encoding, dummy encoding
- **Ordinal encoding**: mappar kategorier till heltal och förutsätter ordning.
- **One-hot encoding**: skapar en binär kolumn per kategori.
- **Dummy encoding**: som one-hot men tar bort en kolumn (referenskategori) för att undvika perfekt multikollinearitet.

## 17. Ordinal eller nominal – vem har rätt?
Det beror på kontext. Färger är oftast nominala, men om man definierar en ordning i en viss situation kan de behandlas som ordinala. Tolkningen är därför kontextberoende.

## 18. Parametrar vs hyperparametrar
- **Parametrar** lärs från data under träning (t.ex. vikter i en linjär modell).
- **Hyperparametrar** sätts innan träning och styr lärandet (t.ex. antal träd i random forest, C i SVM).
Hyperparametrar väljs med t.ex. grid search och korsvalidering, medan parametrar optimeras av träningsalgoritmen.

## 19. Overfitting vs underfitting
- **Underfitting**: modellen är för enkel och presterar dåligt på både träning och test.
- **Overfitting**: modellen passar träningsdata för hårt och presterar sämre på ny data.
Upptäcks genom att jämföra träning/validering/test.
Åtgärder: mer data, regularisering, justera hyperparametrar, enklare/modernt modellval, bättre features.
