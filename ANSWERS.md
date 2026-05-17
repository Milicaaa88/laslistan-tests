# Teorifrågor

## 1. Enhetstest, integrationstest, regressionstest och prestandatest

Ett enhetstest kollar en liten del av koden för sig, till exempel en metod i en klass. Ett integrationstest kollar att flera delar funkar ihop, till exempel att BookStore och FavoriteBooks samarbetar. Regressionstest är när man kör om befintliga tester efter ändringar så att inget som fungerade förut har gått sönder. Prestandatest mäter hur snabbt något går eller hur mycket belastning systemet klarar.

## 2. Test-Driven Development (TDD)

Man skriver först ett test som failar och beskriver vad koden ska göra. Sedan skriver man så lite kod som möjligt tills testet blir grönt. Därefter kan man städa upp koden om det behövs, men testerna ska fortfarande vara gröna. Det kallas ofta rött–grönt–refaktorera.

## 3. BDD jämfört med TDD

TDD handlar mycket om kod och enstaka delar, och testerna skrivs ofta direkt i Python eller liknande. BDD börjar med exempel på hur användaren ska uppleva systemet, ofta i Gherkin med Given/When/Then. Stegdefinitionerna kopplar texten till automation, till exempel Playwright. TDD passar bra på backend och enheter; BDD passar bra när man vill testa hela flöden i webbläsaren.

## 4. Tester för en fullstack-app som Läslistan

Jag skulle ha enhetstester på logiken för böcker och favoriter eftersom de går snabbt att köra. Integrationstester på att modulerna i backend hänger ihop. I webbläsaren skulle jag köra några viktiga flöden med E2E, till exempel katalog, favoriter, lägga till bok och navigation. Alla tester kan köras i CI vid push så man märker fel tidigt. Prestandatest behövs mest om sidan ska hantera väldigt många användare samtidigt; annars räcker det att regressionen täcks av testerna man redan har.
