[Lee esta página en español](README.md)

# PowerPoint template for SAP

A presentation template about SAP products, with layouts, icons and fonts ready to use.

> This is a community template. **It is not an official SAP SE product and SAP does not endorse it.** The SAP brands belong to SAP SE ([credits](docs/credits.md)).

![Three ways to use the template: by hand in PowerPoint, with an AI assistant or with a program that reads a file.](docs/images/three-ways.en.svg)

## The idea in one minute

On Friday you present a change to an SAP system to your managers. You have the ideas, but each slide takes time: finding icons, aligning boxes and picking colors.

With this template:

1. **📂 Open** the file in PowerPoint.
2. **🧩 Choose** one of its 12 layouts, such as the cover, the before and after or the plan in phases.
3. **✍️ Write** your content and add the SAP icons it includes.
4. **✅ Check** the result before you send it.

## Words you will find

| Word | What it means |
| --- | --- |
| Template | A file with the design done, where you add the content. |
| SAP | The company that makes management software for other companies. |
| AI assistant | A program that writes from what you ask, such as Copilot or Claude. |
| JSON | A text file with ordered data that a program can read. |
| Terminal | The window where you give the computer written orders. |

## Quick start

**Without programming.** Download [the template](templates/plantilla-sap-2026.pptx) and install the fonts in the folders [72 Brand](assets/fonts/sap-72-brand), [72](assets/fonts/sap-72) and [72 Mono](assets/fonts/sap-72-mono). Open the file: it has 24 sample slides to copy and change.

**With a program.** You need [Git](https://git-scm.com/downloads) and [Python](https://www.python.org/downloads/) 3.11 or later. Type this in a terminal:

```bash
git clone https://github.com/SVN11X/sap-pptx-template
cd sap-pptx-template
python -m pip install -e .
python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx
```

The program answers in Spanish with the path of the new file:

```text
Presentacion generada: ...estudio-sap.pptx (19 diapositivas)
```

## One step further: what happens inside

![You write the content in a file, a program builds the deck and another program checks it.](docs/images/how-it-works.en.svg)

You write the content in a JSON file and a program builds the slides with the layouts of the template. Another program checks things such as contrast, amount of text and icons:

```bash
python scripts/ux_lint.py templates/plantilla-sap-2026.pptx
```

The repository also has instructions for AI assistants and an MCP server. MCP is a standard way for an assistant to use tools on your computer.

## Go deeper

| If you want to | Read |
| --- | --- |
| See the 12 layouts, the colors, Copilot and every command | [Reference](docs/reference.md) |
| Use the template step by step | [User guide (in Spanish)](docs/guia-usuario.md) |
| Choose an icon | [Icon catalog (in Spanish)](docs/catalogo-iconos-sap.md) |
| Connect an AI assistant | [MCP integrations (in Spanish)](docs/mcp-integraciones.md) |

## Contributing

Open a task in the Issues tab of the repository. The rules for changes are in [AGENTS.md](AGENTS.md).

## License

The code and the template use the [MIT](LICENSE) license, which allows using and changing them. The SAP fonts, icons and images have their own terms, described in the [credits](docs/credits.md).
