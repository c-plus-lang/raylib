# C plus

`#import <raylib>` loads `raylib/main.cp`, exposing raylib's public declarations
directly, for example `InitWindow(...)` and `Color`. Alternatively,
`#import <raylib/api>` exposes them in the `api` namespace, as
`api:InitWindow(...)` and `api:Color`. Both modules are copies of the upstream
public header, not rewritten implementations. Run
`python3 tools/cplus-sync.py` after updating `src/raylib.h`.

```c
#import <raylib>

int main(void) {
    InitWindow(800, 450, "C plus and raylib");
    SetTargetFPS(60);
    while (!WindowShouldClose()) {
        BeginDrawing();
        Color background = { 245, 245, 245, 255 };
        ClearBackground(background);
        EndDrawing();
    }
    CloseWindow();
    return 0;
}
```

Build and install raylib separately using its normal build instructions; the
package manifest supplies the header/module search path and links `raylib`.
For example, on Linux, build and install a shared raylib using upstream's
instructions, then refresh the system library cache if needed. To prepare a
local `cppm` package, from this directory run:

```sh
mkdir -p ~/.cache/cplus/packages/raylib/6.5.0-dev/src/raylib
cp package.toml ~/.cache/cplus/packages/raylib/6.5.0-dev/
cp src/raylib.h ~/.cache/cplus/packages/raylib/6.5.0-dev/src/
cp src/raylib/*.cp ~/.cache/cplus/packages/raylib/6.5.0-dev/src/raylib/
```

Add `raylib = "6.5.0-dev"` under `[dependencies]` in your project. The package
cache should not be modified after it has been resolved into a lockfile. The
official upstream Git repository does not contain this manifest, so it cannot
yet be used directly as a `cppm` Git dependency.

The compiler currently keeps C preprocessor macros private to namespaced modules. Include
`<raylib.h>` directly if you need raylib macros such as color constants, or
construct colors explicitly. The integration requires a compatible native
raylib library; it does not compile raylib automatically.

Run `python3 tests/cplus.py` from this directory to check the package and module
against a small test library (requires the neighboring `cppm` and `cpc`).
