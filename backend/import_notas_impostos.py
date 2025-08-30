import os
import sys
import re
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.main import app, db
from src.models.nota import Nota
from src.models.imposto import Imposto

def parse_record(record_str):
    data = {}
    lines = record_str.strip().split("\n")
    for line in lines[1:]:
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            if value == "nan":
                data[key] = None
            elif key in ["desconto", "cambio", "praco1f", "praco2f", "praco3f", "imposto"]:
                try:
                    data[key] = float(value)
                except (ValueError, TypeError):
                    data[key] = None
            elif key in ["idn", "idc", "ide", "pago", "praco1", "praco2", "praco3", "taxa1v", "taxa2v", "taxa3v"]:
                try:
                    data[key] = int(value)
                except (ValueError, TypeError):
                    data[key] = None
            else:
                data[key] = value
    return data

def import_notas(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    records = re.split(r"Registro \d+:", content)
    records = [r for r in records if r.strip()]

    with app.app_context():
        for record_str in records:
            data = parse_record(record_str)
            if data:
                # Convert data string to datetime object if necessary
                if data.get("data"):
                    try:
                        data["data"] = datetime.strptime(data["data"], "%m/%d/%y %H:%M:%S").strftime("%Y-%m-%d %H:%M:%S")
                    except ValueError:
                        pass # Keep as string if parsing fails

                nota = Nota(**data)
                db.session.add(nota)
        db.session.commit()
    print(f"{len(records)} notas importadas com sucesso.")

def import_impostos(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    records = re.split(r"Registro \d+:", content)
    records = [r for r in records if r.strip()]

    with app.app_context():
        for record_str in records:
            data = parse_record(record_str)
            if data:
                imposto = Imposto(**data)
                db.session.add(imposto)
        db.session.commit()
    print(f"{len(records)} impostos importados com sucesso.")

if __name__ == "__main__":
    notas_file = "/home/ubuntu/upload/notas_reformatted.txt"
    impostos_file = "/home/ubuntu/upload/impostos_reformatted.txt"

    print("Importando notas...")
    import_notas(notas_file)
    print("Importando impostos...")
    import_impostos(impostos_file)
    print("Importação concluída.")


