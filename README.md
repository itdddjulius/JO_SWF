# SWF to HTML5 Generator

This project refactors `app/generate_player.py` into a small Python app with two input fields and a **GENERATE** button.

## What it does

- **FIELD1** = source location of the SWF file
  - the user can **select a local file**
- **FIELD2** = destination directory where the generated `index.html` will be stored
  - the user can **select a local directory**
- Clicking **GENERATE**:
  - validates the SWF path
  - creates the destination directory if needed
  - copies the SWF into the destination directory
  - generates a responsive HTML5 `index.html` in that destination directory

The generated HTML uses:
- Ruffle
- Bootstrap
- Tailwind CSS
- Font Awesome
- black background
- white text
- green buttons
- a footer link to `https://raiiarcomio.com`
- a CONTACT footer link that opens a popup modal linking to `https://raiiarcomio.com/contact2`
- permanently visible navbar links
- a three-line button that opens an extra info panel instead of hiding the navbar links

## Project layout

```text
swf_player_project/
├── app/
│   ├── generate_player.py
│   ├── requirements.txt
│   └── swf/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── README.md
└── workspace/
    ├── input/
    └── output/
```

## Files

### `app/generate_player.py`
Main Python application.

It has two run modes:

1. **GUI mode**
   - opens a desktop form with:
     - FIELD1
     - FIELD2
     - GENERATE button
   - FIELD1 uses a **local file picker**
   - FIELD2 uses a **local directory picker**

2. **Headless mode**
   - used by Docker
   - reads:
     - `SWF_PATH`
     - `OUTPUT_DIR`
   - generates output without opening a GUI

### `app/requirements.txt`
No external Python packages are required.

### `Dockerfile`
Runs the generator in headless mode.

### `docker-compose.yml`
Mounts local input/output folders into the container.

### `workspace/input`
Put your source SWF file here when using Docker.

### `workspace/output`
The generated `index.html` and copied SWF file appear here.

## How to use locally

### Run the GUI app

```bash
cd app
python generate_player.py
```

### Example

- FIELD1:
```text
/Users/you/Desktop/game.swf
```

- FIELD2:
```text
/Users/you/Desktop/generated_player
```

Click **GENERATE**.

Result:
```text
/Users/you/Desktop/generated_player/index.html
/Users/you/Desktop/generated_player/game.swf
```

## How to use with Docker

### 1. Place your SWF file in:

```text
workspace/input/sample.swf
```

### 2. Build and run:

```bash
docker compose up --build
```

### 3. Result appears in:

```text
workspace/output/index.html
workspace/output/sample.swf
```

## Example flow

### Example 1
FIELD1:
```text
C:/games/demo.swf
```
FIELD2:
```text
C:/games/output
```

Generated files:
```text
C:/games/output/index.html
C:/games/output/demo.swf
```

### Example 2
Using Docker input:
```text
workspace/input/sample.swf
```

Docker output:
```text
workspace/output/index.html
workspace/output/sample.swf
```

## Notes

- The SWF is not truly converted into native HTML5 source code.
- Instead, the generator creates an **HTML5 page that loads the SWF through Ruffle**.
- This is the practical browser-friendly way to play many SWF files today.

## Troubleshooting

### Error: SWF file not found
Check that FIELD1 points to a real `.swf` file.

### Error: FIELD1 must point to a .swf file
Use a file path ending in `.swf`.

### Docker run fails
Check that:
- `workspace/input/sample.swf` exists
- Docker Desktop is running

## Author

Another Website by Julius Olatokunbo  
https://raiiarcomio.com
