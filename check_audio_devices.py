#!/usr/bin/env python
"""Script para listar dispositivos de áudio disponíveis"""

import sounddevice as sd
import sys

print("\n" + "="*80)
print("DISPOSITIVOS DE ÁUDIO DETECTADOS")
print("="*80 + "\n")

devices = sd.query_devices()

for i, device in enumerate(devices):
    name = device['name']
    input_ch = device['max_input_channels']
    output_ch = device['max_output_channels']
    
    # Identificar tipo
    is_input = input_ch > 0
    is_output = output_ch > 0
    
    tipo = []
    if is_input:
        tipo.append("INPUT")
    if is_output:
        tipo.append("OUTPUT")
    
    tipo_str = "/".join(tipo) if tipo else "N/A"
    
    # Procurar por loopback
    name_lower = name.lower()
    is_loopback = any(kw in name_lower for kw in ["loopback", "stereo mix", "estéreo mix", "mixagem estéreo", "what you hear", "wave out mix"])
    
    loopback_marker = " <-- LOOPBACK ENCONTRADO!" if is_loopback else ""
    
    print(f"[{i:2d}] {name:50s} | {tipo_str:12s} | In:{input_ch} Out:{output_ch}{loopback_marker}")

print("\n" + "="*80)
print("RESUMO")
print("="*80)

# Procurar por loopback
loopback_devices = []
for i, device in enumerate(devices):
    name_lower = device['name'].lower()
    if any(kw in name_lower for kw in ["loopback", "stereo mix", "estéreo mix", "mixagem estéreo", "what you hear", "wave out mix"]):
        loopback_devices.append((i, device['name']))

if loopback_devices:
    print(f"\n✅ LOOPBACK/STEREO MIX DETECTADO:")
    for i, name in loopback_devices:
        print(f"   [{i}] {name}")
else:
    print("\n❌ NENHUM LOOPBACK/STEREO MIX ENCONTRADO")
    print("\nPossíveis soluções:")
    print("1. Ative 'Stereo Mix' nas configurações de som do Windows")
    print("2. Verifique se seu driver de áudio suporta Stereo Mix")
    print("3. Reinicie a aplicação após ativar Stereo Mix")

print("\n")
