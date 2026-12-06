# Black Recon Framework

<img width="1024" height="572" alt="logo" src="https://github.com/user-attachments/assets/b11b76b4-a5e9-48d2-b531-b896180489f3" />

Recon Framework is a personal project written in Python, focused on reconnaissance and information gathering.

The project brings together different tools in a single command-line interface, allowing users to manage targets and run reconnaissance tasks from one place.

This framework is also part of my learning process. I'm developing it to improve my Python programming skills, understand how security tools work, and gain more experience with networking and offensive security.

It is still a work in progress, and I intend to keep improving it and adding new features as I learn.

## Features

- Interactive command-line interface.
- Target management.
- Support for multiple targets.
- Pipe support for importing targets from standard input.
- Modular structure.
- DNS reconnaissance.
- TCP port scanning.
- Website crawling.
- Email discovery.

## Requirements

- Python 3.10 or newer.
- Git.
- pip.

The framework is designed to run on Linux, Windows and macOS.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/recon-framework.git
```

Enter the project directory:

```bash
cd recon-framework
```

### Linux

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

Using PowerShell:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### macOS

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

Install the external libraries used by the tools:

```bash
pip install requests beautifulsoup4 dnspython
```

## Usage

Start the framework from the project directory:

**Linux / macOS:**

```bash
python3 main.py
```

**Windows:**

```powershell
py main.py
```

The main menu allows you to manage targets and access the available tools.

### Available Tools

| Tool | Description |
| --- | --- |
| blackDNS | DNS reconnaissance and record enumeration |
| blackPorts | TCP port scanning |
| blackCrawl | Website crawling |
| blackMail | Email discovery |

### Target Management

Targets can be added manually through the main menu.

The framework also supports importing targets through standard input using pipes.

For example, you can provide a text file containing multiple targets:

```bash
cat list.txt | python3 main.py
```

Each line in the file is treated as an individual target.

Example `list.txt`:

```text
example.com
google.com
github.com
```

The imported targets are automatically added to the framework's target list.

You can also add more targets manually through the main menu after importing targets through a pipe. The manually added targets are appended to the existing list instead of replacing the imported ones.

When no pipe is provided, the framework starts normally and allows you to manage targets through its interactive interface.

### Command Examples

**blackDNS**

```text
blackDNS #> -t example.com
blackDNS #> -at
```

**blackPorts**

```text
blackPorts #> -t example.com
blackPorts #> -t example.com -p 80 443
blackPorts #> -at
```

**blackCrawl**

```text
blackCrawl #> -t example.com
blackCrawl #> -at
```

**blackMail**

```text
blackMail #> -t example.com
blackMail #> -at
```

Use `-h` or `--help` inside a tool to see its available arguments.

## Project Structure

```text
recon-framework/
│
├── main.py
├── target.py
│
└── tools/
    ├── blackDNS.py
    ├── blackPorts.py
    ├── blackCrawl.py
    └── blackMail.py
```

Each tool is stored in its own Python module. This makes the project easier to organize, maintain and expand with new functionality.

The target management class is responsible for storing and providing the target list to the different tools, avoiding unnecessary dependencies between modules.

## Future Plans

This project is still under development. I intend to keep working on it as I improve my knowledge of Python, networking and cybersecurity.

Some of my goals for the future are:

- Improve the existing tools.
- Develop new reconnaissance tools.
- Improve scanning performance.
- Add better error handling.
- Improve the organization and presentation of results.
- Expand the framework's functionality.
- Improve compatibility across different operating systems.

The goal is to gradually turn this collection of tools into a more complete reconnaissance framework while continuing to learn throughout the development process.

## Disclaimer

This project is intended for educational purposes and authorized security testing only.

Only use these tools against systems you own or have explicit permission to test.

## Author

A personal project developed as part of my journey learning Python programming and offensive security.
