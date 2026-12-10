## Opgave - Ekstra Mange Lag: 1000 ord<br />

**Tags:** `forensics`

**Beskrivelse:**
```
Jimmy Excess er typen, der ikke gør tingene som alle andre. Hans excentriske natur og nyfundne
interesse for sikkerhed og privatliv har ledt ham ad nye veje.

Billeder siger mere end tusind ord, og det gør Mr. Excess brug af denne gang. Find den hemmelige
besked, som er gemt i brevet.
```

### Løsning:
I denne opgave får man en mail, hvor der skulle være et billede, men i stedet er det bare teksten msg.jpg.
<img width="1365" height="500" alt="image" src="https://github.com/user-attachments/assets/93757104-b002-4268-a008-a8911145cf19" />

Hvis man tager mailen og smider den ind i CyberChef, kan man se at i bunden af mailen, at billedet er vedhæftet, men en det er encoded som base64.
```
--000000000000347fb906618c973b--
Content-Type: image/jpeg; name="msg.jpg"
Content-Transfer-Encoding: base64
```

Tager man den lange encoded base64 streng, og decoder den fra base64, og renderer billedet får man flaget.
<img width="1006" height="387" alt="image" src="https://github.com/user-attachments/assets/b5df28a1-ad7f-41a6-9595-e9841d3a9ea2" />

<br />

🏁 **Flag:** ```NC3{B1773D3r_5kjU73R_1kk3_4Lt}```
