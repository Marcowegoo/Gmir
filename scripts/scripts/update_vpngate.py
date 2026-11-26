import csv
import io
import requests

SOURCE_URL = "http://www.vpngate.net/api/iphone/"
OUTPUT_FILE = "vpngate.csv"


def main() -> None:
  resp = requests.get(SOURCE_URL, timeout=20)
  resp.raise_for_status()

  lines = [
      line
      for line in resp.text.splitlines()
      if line.strip() and not line.startswith("*vpn_servers") and line.strip() != "*"
  ]

  if len(lines) < 2:
    raise RuntimeError("Empty or invalid response from VPN Gate")

  reader = csv.DictReader(io.StringIO("\n".join(lines)))
  if not reader.fieldnames or "IP" not in reader.fieldnames:
    raise RuntimeError("Missing IP column in CSV")

  with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
  main()
