import figlet from "figlet";
import chalk from "chalk";
import readline from "readline";

const TEMAN = [
  { namn: "Eldröd",    färg: t => chalk.bold.red(t) },
  { namn: "Havsblå",  färg: t => chalk.bold.cyan(t) },
  { namn: "Lönngrön", färg: t => chalk.bold.green(t) },
  { namn: "Gyllene",  färg: t => chalk.bold.yellow(t) },
  { namn: "Lila",     färg: t => chalk.bold.magenta(t) },
  { namn: "Vit",      färg: t => chalk.bold.white(t) },
  { namn: "Regnbåge", färg: regnbåge },
];

const TYPSNITT = [
  "Standard",
  "Big",
  "Doom",
  "Banner",
  "Block",
  "Slant",
  "3D-ASCII",
  "ANSI Shadow",
];

const REGNBÅGE_FÄRGER = [
  chalk.red, chalk.yellow, chalk.green,
  chalk.cyan, chalk.blue, chalk.magenta,
];

function regnbåge(text) {
  return text
    .split("")
    .map((c, i) => REGNBÅGE_FÄRGER[i % REGNBÅGE_FÄRGER.length](c))
    .join("");
}

function rendrera(text, typsnitt, tema) {
  return new Promise((res, rej) =>
    figlet.text(text, { font: typsnitt }, (err, data) =>
      err ? rej(err) : res(tema.färg(data))
    )
  );
}

function fråga(rl, prompt) {
  return new Promise(res => rl.question(prompt, res));
}

function visaLista(rubrik, alternativ) {
  console.log(`\n${chalk.bold.white(rubrik)}`);
  alternativ.forEach((a, i) =>
    console.log(`  ${chalk.gray(i + 1 + ".")} ${typeof a === "string" ? a : a.namn}`)
  );
}

async function meny() {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });

  console.clear();
  console.log(chalk.bold.magenta("╔══════════════════════════════╗"));
  console.log(chalk.bold.magenta("║   🎨  ASCII-KONSTGENERATOR   ║"));
  console.log(chalk.bold.magenta("╚══════════════════════════════╝"));
  console.log(chalk.gray('Skriv "avsluta" för att stänga.\n'));

  while (true) {
    const text = (await fråga(rl, chalk.cyan("\nDin text: "))).trim();
    if (!text || text.toLowerCase() === "avsluta") break;

    visaLista("Välj färgtema:", TEMAN);
    const temaVal = parseInt(await fråga(rl, chalk.cyan("Tema (1-7, Enter = slumpa): "))) - 1;
    const tema = isNaN(temaVal) || temaVal < 0 || temaVal >= TEMAN.length
      ? TEMAN[Math.floor(Math.random() * TEMAN.length)]
      : TEMAN[temaVal];

    visaLista("Välj typsnitt:", TYPSNITT);
    const typsnittsVal = parseInt(await fråga(rl, chalk.cyan("Typsnitt (1-8, Enter = slumpa): "))) - 1;
    const typsnitt = isNaN(typsnittsVal) || typsnittsVal < 0 || typsnittsVal >= TYPSNITT.length
      ? TYPSNITT[Math.floor(Math.random() * TYPSNITT.length)]
      : TYPSNITT[typsnittsVal];

    console.log(`\n${chalk.gray("─".repeat(60))}`);
    console.log(chalk.gray(`  Tema: ${tema.namn}  |  Typsnitt: ${typsnitt}`));
    console.log(chalk.gray("─".repeat(60)) + "\n");

    try {
      const konst = await rendrera(text, typsnitt, tema);
      console.log(konst);
    } catch {
      const enklare = await rendrera(text, "Standard", tema);
      console.log(chalk.yellow("(Typsnitt ej tillgängligt, använder Standard)"));
      console.log(enklare);
    }

    const igen = await fråga(rl, chalk.gray("\nTryck Enter för ny text, eller skriv något..."));
  }

  rl.close();
  console.log(chalk.bold.magenta("\nHej då! 🎨\n"));
}

meny();
