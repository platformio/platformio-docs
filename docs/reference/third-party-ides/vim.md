# Vim

:::warning

Community-maintained. PlatformIO Labs does not maintain or support this integration; debugging, PlatformIO Home and unit testing may not work. For the best experience use [PlatformIO IDE](../../ide/index.md).

:::

[Vim](http://www.vim.org/) is an open-source, powerful and configurable text editor. Vim is designed for use both from a command-line interface and as a standalone application in a graphical user interface.

![](./img/ide-platformio-vim.png)

## Integration {#integration}

Integration process consists of these steps:

1. Open system Terminal and install [PlatformIO Core (CLI)](../../core/index.md)
2. Create new folder for your project and change directory (`cd`) to it
3. Generate a project using PlatformIO Core Project Generator ([`pio project init --ide`](../cli/pio-project/init.md#cmdoption-pio-project-init-ide))
4. Import project in IDE.

### Project generator {#project-generator}

Choose board `ID` using [pio boards](../cli/pio-boards.md) command or the [Boards](../../hardware/boards/index.md) catalog and generate project via [`pio project init --ide`](../cli/pio-project/init.md#cmdoption-pio-project-init-ide) command:

```bash
pio project init --ide vim --board <ID>
```

:::warning

The libraries which are added, installed or used in the project after generating process won't be reflected in IDE. To fix it you need to reinitialize project using [pio project init](../cli/pio-project/init.md) (repeat it).

:::

Recommended bundles:

- [C/C++/ObjC language server supporting cross references, hierarchies, completion and semantic highlighting](https://github.com/MaskRay/ccls)
- [Async language server protocol plugin for vim and neovim](https://github.com/prabirshrestha/vim-lsp)
- ["vim-pio" Plugin](https://github.com/normen/vim-pio)
- ["Neomake-PlatformIO" Plugin](https://github.com/coddingtonbear/neomake-platformio)

### Index the project with ccls

From the project root, generate a [compilation database](../../core/compile-commands.md)
so ccls can read the compiler arguments used to build your project.

```bash
pio run -t compiledb
```

By default, PlatformIO writes `compile_commands.json` to the project root.
Regenerate the file when you change build flags, dependencies or source files.

To apply custom flags in `.ccls` to files listed in the database, replace its
first compiler-driver line with `%compile_commands.json` and keep the flags
below it. See the [ccls project setup guide](https://github.com/MaskRay/ccls/wiki/Project-Setup#compile_commandsjson-1).

### Build and upload from Vim

Add this `Makefile` to your project directory. Indent each recipe line with a literal tab, not spaces.

```make
# Uncomment lines below if you have problems with $PATH
#SHELL := /bin/bash
#PATH := /usr/local/bin:$(PATH)

all:
	pio -f -c vim run

upload:
	pio -f -c vim run --target upload

clean:
	pio -f -c vim run --target clean

program:
	pio -f -c vim run --target program

uploadfs:
	pio -f -c vim run --target uploadfs

update:
	pio -f -c vim update
```

Pre-defined targets:

- `Build` - Build project without auto-uploading
- `Clean` - Clean compiled objects.
- `Upload` - Build and upload (if no errors)
- `Upload using Programmer` see [Upload using Programmer](/hardware/platforms/atmelavr#atmelavr-upload-via-programmer)
- `Upload SPIFFS image` see [Using Filesystem](/hardware/platforms/espressif8266#platform-espressif-uploadfs)

In Vim, run `:cd /path/to/this/project` and then `:make` to build without uploading. To build and upload, run `:make upload`.

:::note

To bind `Ctrl+B` to build without uploading, add `nnoremap <C-b> :make<CR>` to `~/.vimrc`.

:::

## Articles / manuals {#articles-manuals}

- [コマンドラインでArduino開発 : vim + platformio (Arduino development at the command line: VIM + PlatformIO, Japanese)](http://qiita.com/caad1229/items/7b5fb47f034ae6e0baf2)
