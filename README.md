# Weather CLI

A command-line weather tool written in Python. Get current weather conditions for any city using the [wttr.in](https://wttr.in) API.

## Features

- Current weather conditions (temperature, humidity, wind, UV index)
- Forecast display
- No external dependencies (uses only Python standard library)
- Clean, formatted output

## Usage

```bash
# Current weather
python3 weather_cli.py "London"

# Full forecast
python3 weather_cli.py "Tokyo" --forecast
```

## Make executable

```bash
chmod +x weather_cli.py
./weather_cli.py "Paris"
```

## License

MIT
