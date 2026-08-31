# -*- coding: utf-8 -*-
import hashlib
import os
from datetime import datetime

ORIGINAL_DRIVE_PREFIX = "E:" #Prefixo original do caminho
TARGET_DRIVE_PREFIX = r"\\exemplo.com.br\EXP\EXEMPLO" 

DRY_RUN = True  # Mude para False apenas quando for executar a exclusão real
BLOCK_SIZE = 1024 * 1024
REPORT_PATH = r"C:\Users\Public\Desktop\relatorio_limpeza.txt"

GROUPS = [
    
    #colocar os caminhos aqui!

]

def adjust_drive(path: str) -> str:
    if path.upper().startswith(ORIGINAL_DRIVE_PREFIX.upper()):
        return TARGET_DRIVE_PREFIX + path[len(ORIGINAL_DRIVE_PREFIX):]
    return path

def get_file_hash(path):
    hasher = hashlib.md5()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(BLOCK_SIZE):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception:
        return None

def main():
    print(f"Iniciando varredura e validação de {len(GROUPS)} grupos...")
    adjusted_groups = [[adjust_drive(p) for p in group] for group in GROUPS]

    missing = []
    valid_duplicates = []
    deletion_logs = []

    for group in adjusted_groups:
        existing_in_group = []
        group_failed = False
        for path in group:
            if not os.path.isfile(path):
                missing.append(path)
                group_failed = True
            else:
                try:
                    with open(path, "rb") as f:
                        f.read(1)
                    existing_in_group.append(path)
                except Exception as e:
                    missing.append(f"{path} (ERRO AO LER: {e})")
                    group_failed = True
        
        if not group_failed and len(existing_in_group) > 1:
            hashes = {}
            for p in existing_in_group:
                h = get_file_hash(p)
                if h:
                    hashes[h] = hashes.get(h, []) + [p]
            
            for h, paths in hashes.items():
                if len(paths) > 1:
                    valid_duplicates.append(paths)
                    
                    # Lógica de exclusão aplicada aqui
                    keeper = paths[0]
                    for p_to_delete in paths[1:]:
                        if not DRY_RUN:
                            try:
                                os.remove(p_to_delete)
                                deletion_logs.append(f"[APAGADO COM SUCESSO] {p_to_delete}")
                            except Exception as e:
                                deletion_logs.append(f"[ERRO AO APAGAR] {p_to_delete}: {e}")
                        else:
                            deletion_logs.append(f"[SIMULAÇÃO - SERIA APAGADO] {p_to_delete}")

    report_lines = []
    report_lines.append("RELATÓRIO DE LIMPEZA DE ARQUIVOS DUPLICADOS")
    report_lines.append(f"Gerado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append(f"Modo: {'DRY_RUN (simulação, nada apagado)' if DRY_RUN else 'EXECUÇÃO REAL (arquivos foram apagados)'}")
    report_lines.append("=" * 90)

    report_lines.append(f"\n[1] ARQUIVOS DUPLICADOS VALIDADOS ({len(valid_duplicates)} grupos):")
    report_lines.append("Instrução: O primeiro arquivo foi mantido e os demais foram/serão apagados.\n")
    
    if valid_duplicates:
        for i, dup_group in enumerate(valid_duplicates, 1):
            report_lines.append(f"  📁 Grupo {i}:")
            for index, p in enumerate(dup_group):
                if index == 0:
                    report_lines.append(f"     [MANTER] {p}")
                else:
                    status = "[APAGADO]" if not DRY_RUN else "[MARCADO PARA APAGAR]"
                    report_lines.append(f"     {status} {p}")
            report_lines.append("")
    else:
        report_lines.append("  Nenhum grupo com duplicatas válidas encontradas.")

    if deletion_logs:
        report_lines.append("=" * 90)
        report_lines.append(f"\n[2] LOG DE AÇÕES DE EXCLUSÃO:")
        for log in deletion_logs:
            report_lines.append(f"  - {log}")

    report_lines.append("=" * 90)
    report_lines.append(f"\n[3] ARQUIVOS NÃO ENCONTRADOS / NÃO DUPLICADOS ({len(missing)} arquivos):")
    
    if missing:
        for m in missing:
            report_lines.append(f"  - {m}")
    else:
        report_lines.append("  Nenhum arquivo ausente.")

    try:
        with open(REPORT_PATH, "w", encoding="utf-8") as f:
            f.write("\n".join(report_lines))
        print(f"\nVarredura concluída! Relatório salvo com SUCESSO em: {REPORT_PATH}")
    except Exception as e:
        print(f"\nErro ao tentar salvar o relatório: {e}")

    input("\nPressione ENTER para fechar a janela...")

if __name__ == "__main__":
    main()