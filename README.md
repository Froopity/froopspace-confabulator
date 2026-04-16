Simple static site generator for the froopsule.

Reads the `source` folder and converts it into files to go into `static`.

Source layout:
```
source
├── templates
│   ├── index.gmit
│   └── glog
│       ├── post.gmit
│       ├── recipe.gmit
│       └── index.gmit
├── content
│   └── glog
│       ├── post-2026-04-14.gmi
│       ├── post-2026-04-15-bingus.gmi
│       └── recipe-2026-04-15-dingus.gmi
└── chunks
    ├── header.gmi
    └── footer.gmi

(generated)
static
├── index.gmi
└── glog
    ├── index.gmi
    ├── 2026-04-14.gmi
    ├── 2026-04-15-bingus.gmi
    └── 2026-04-15-dingus.gmi
```

`gmit` is a gemtext template. It carries the same semantics as gemtext but with an additional syntax: `{{variable}}`. These variables will be filled by the generator at runtime. This will be used to place dynamic content such as source file text, recent post widget, etc.
Template variables MUST be on their own line.

KEEP IT SIMPLE. GROW ORGANICALLY.

Every folder in `content` generates an `index.gmi`, based from the `index.gmit`. If no template exists, a warning is raised.
Every `.gmi` in `content` is named `<type>-<name>.gmi`. Each file will be translated into the matching `<type>.gmit`, with the `content` variable being replaced by the gemtext in its entirety.
