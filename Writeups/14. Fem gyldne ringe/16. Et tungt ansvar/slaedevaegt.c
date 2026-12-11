#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define PACKAGE_WEIGHT 5
#define MAX_WEIGHT 1000
#define DELIVERY_TARGET 10000

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);

    puts("");
    puts("        ❄        🎄        ❄");
    puts("  ╔══════════════════════════════╗");
    puts("  ║     NORDPOLENS PAKKESTUE     ║");
    puts("  ║        Digital slædevægt     ║");
    puts("  ╚══════════════════════════════╝");
    puts("");
    puts("Systemstatus: Driftsklar");
    puts("Vægtbegrænsning: Aktiv");
    puts("");
    printf("  Vægt pr. pakke:       %5u kg\n", PACKAGE_WEIGHT);
    printf("  Maksimal last:        %5u kg\n", MAX_WEIGHT);
    printf("  Dagens leverancemål:  %5u pakker\n", DELIVERY_TARGET);
    puts("");

    char input[64];
    char *end;

    printf("Antal pakker til pålæsning: ");

    if (!fgets(input, sizeof(input), stdin))
        return 1;

    unsigned long boxes = strtoul(input, &end, 10);

    if (end == input || (*end != '\n' && *end != '\0') ||
        boxes == 0 || boxes > UINT16_MAX)
    {
        puts("Ugyldigt antal pakker.");
        return 1;
    }

    puts("");
    puts("Pålæsning gennemført. Vejer slæden...");

    uint16_t weight = (uint16_t)(boxes * PACKAGE_WEIGHT);

    puts("");
    puts("        ╭────────────────────╮");
    puts("        │   SLÆDENS LAST     │");
    puts("        │                    │");
    printf("        │     %5u kg       │\n", (unsigned int)weight);
    puts("        │                    │");
    puts("        ╰────────────────────╯");
    puts("");

    if (weight > MAX_WEIGHT)
    {
        puts("🔴 LAST AFVIST");
        puts("Den tilladte vægt er overskredet.");
        puts("Rudolf ånder lettet op.");
        return 0;
    }

    printf("🟢 LAST GODKENDT - %lu pakker\n", boxes);

    if (boxes < DELIVERY_TARGET)
    {
        puts("Dagens leverancemål er ikke opfyldt.");
        puts("Produktionsnissen ryster skuffet på hovedet.");
        return 0;
    }

    puts("");
    puts("Dagens leverancemål er opfyldt!");
    puts("Produktionsnissen jubler. Rudolf gør ikke.");
    puts("");
    puts("Slæden er godkendt til afgang.");
    puts("Arbejdstilsynet har ingen yderligere bemærkninger.");
    puts("");

    FILE *flag = fopen("flag.txt", "r");
    if (!flag)
        return 1;

    char line[128];
    if (fgets(line, sizeof(line), flag))
        fputs(line, stdout);

    fclose(flag);
    return 0;
}
