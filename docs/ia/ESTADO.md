# ESTADO DEL PROYECTO: Clases

**Última actualización:** 08/12/2026
**Responsable:** MaikikiaM / Antigravity AI

## 1. Misión y Alcance
Repositorio docente privado de apoyo escolar y universitario en Matemáticas, Física y Química. Contiene apuntes definitivos, cuadernos de ejercicios graduados, solucionarios y scripts generadores en LaTeX y Python. 100% anonimizado y libre de grabaciones o datos PII.

## 2. Estructura y Estado Operativo
- `Apuntes-y-Ejercicios/`: Material definitivo para el alumnado y profesorado (.md y .pdf), organizado por materia (`Quimica/`, `Fisica/`, `Matematicas/`) y tema sin prefijos numéricos.
  - `Quimica/Cinetica-Quimica/`: Guía docente completa de Cinética Química para 2.º Bachillerato PAU Madrid / CEU (`apuntes_cinetica_quimica_2bach_pau_madrid.md` y `.pdf`, 7 págs.) y batería optimizada de 30 ejercicios puros de cinética en formato crudo `.docx` (`ejercicios_30_cinetica_quimica.pdf` en 5 págs. y `ejercicios_30_cinetica_quimica_resueltos.pdf` en 8 págs., generados con `Codigo-Fuente/Quimica/generar_30_cinetica.py`, sin termodinámica/equilibrio, leyes integradas, mecanismos ni $E_a$ fuera de Arrhenius).
  - `Matematicas/Integrales/`: Apuntes maestros completos de cálculo integral (`apuntes_integrales.md` y `.pdf`, 38 págs., 85 bloques de ejemplos / 93 apartados resueltos) y guía de preparación docente desde cero para clase de 2 horas en 2.º Bachillerato Ciencias (`apuntes_docente_integrales_desde_cero_2bach_ciencias.md` y `.pdf`, 4 págs.).
  - `Matematicas/Derivadas/`: Añadida `tabla_derivadas.md` y `.pdf` (2 págs., tabla completa simple/compuesta, derivación logarítmica y 10 ejemplos).
- `Codigo-Fuente/`: Scripts generadores Python y fuentes LaTeX (.tex) organizados por materia (incluye `Quimica/apuntes_cinetica_quimica_2bach_pau_madrid.tex`, `Matematicas/apuntes_integrales.tex`, `Matematicas/apuntes_docente_integrales_desde_cero_2bach_ciencias.tex` y `Matematicas/tabla_derivadas.tex`).
- `Diario-Clases/diario.md`: Seguimiento pedagógico y bitácora estructurada por Alumno (Alumno 1, Alumno 2, Alumno 3...).
- `Recursos-Oficiales/`: Enunciados oficiales y temarios de apoyo.
- `registro.txt`: Historial técnico infinito de todas las sesiones de trabajo.

## 3. Estado de Compilación
- Motor KaTeX/Chromium y LaTeX (pdflatex + pgfplots/tcolorbox) validados.
- Todos los scripts Python generadores tienen rutas dinámicas relativas a la nueva estructura sin prefijos numéricos.

## 4. Próximos Pasos
- Mantener protocolo estricto de anonimización en nuevos materiales.
- Sincronización automática mediante regla git-sync en commits.
