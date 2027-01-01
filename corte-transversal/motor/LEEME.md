# Motor 3D (three.js + voz Supertonic)
1. `npm i`; Python: sherpa-onnx soundfile librosa scipy pillow.
2. En `../tts/`: sherpa-onnx-supertonic-3-tts-int8-2026-05-11 (tts-models) y sherpa-onnx-whisper-small.en (asr-models), de k2-fsa/sherpa-onnx. En `../mh/`: clon de makehumancommunity/mpfb2 (mallas CC0).
3. `python human.py ella.json ella.bin.json` (persona), `python voz.py test15.json voz` (voz 9 y tiempos), `python son1.py` (sonido), `bash hoja.sh s1 1.0 2.5` (pruebas), `bash todo.sh` (vídeo, unos 2 min para 13 s).
4. Short 1: `python voz.py short1.json voz2`, `python build2.py` (une el decorado de escena1.js con short1.js en escena2.js), `python son2.py`, `bash hoja2.sh q 1 5 9` (pruebas), `bash todo2.sh` (vídeo, unos 7 min para 66 s).
5. Marca: `python buildm.py`, luego `M=foto node rm.mjs marca_ s 720 m_foto 1` y `M=banner ...`.
6. Largo 1 (horizontal, `HZ=1`): `python human.py otis.json otis.bin.json`, `python voz.py long1.json voz3` (4 min), `python build3.py`, `python son3.py`, `bash hoja3.sh q p0_.5 p12_.3` (pruebas: plano_fracción), `bash todo3.sh` (vídeo; si se corta, sigue donde iba).
7. Short 2: `python voz.py short2.json voz4`, `python build4.py`, `python son4.py`, `bash hoja4.sh q p0_.5 p3_.4` (pruebas), `bash todo4.sh`. Necesita `otis.bin.json` (paso 6).
8. Shorts 3 y 4 (n=5 o 6): `python voz.py short3.json voz5`, `python build56.py 5`, `python son56.py 5`, `E=escena5 bash hoja.sh t p0_.5` (pruebas), `bash todo56.sh 5`, `bash junta56.sh 5`. Para el 4: short4.json, voz6 y 6.
9. Short 5: igual que el paso 8 con short5.json, voz7 y 7.
10. Short 6: igual que el paso 8 con short6.json, voz8 y 8. Trae el avión por fuera, la cabina y la ventanilla (AV, IV, MAR) para los vídeos de aviones.
11. Short 7: igual que el paso 8 con short7.json, voz9 y 9. Trae el avión de tres motores, los mandos, el motor cayendo, el campo y la puerta del baño. El último plano (segundo 52.5) es la portada vertical del primer Short: `node r.mjs escena9 s 1080 h_port 52.5`.
12. Short 8: igual que el paso 8 con short8.json, voz10 y 10, pero con `bash prep.sh 10` en lugar de build56 (además renombra los identificadores que choquen). Trae la trampilla del baño, el hielo, el impacto en el motor y el baño por dentro.
13. Portadas: `bash port.sh 4 cand/f4 16.5` (fotograma sin subtítulos de la escena 4) y `node cartel.mjs carteles.txt` (foto|salida|arriba|abajo por línea).
