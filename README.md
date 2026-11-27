# ChimeneasEtanol

Manual operativo para lanzar un negocio de **chimeneas de bioetanol** desde
Metepec, Estado de México, con un presupuesto inicial menor a **USD 2,000**.

> Documento orientativo. No sustituye asesoría legal, fiscal, aduanal ni de
> certificación. Confirma fracción arancelaria, NOM y régimen fiscal antes de comprar.

El plan completo está en **[manual.md](./manual.md)** (Edición México 2026).

## Resumen ejecutivo

- Con USD 2,000 **no conviene importar un lote desde China**: IGI 35%, IVA 16%,
  DTA 0.8%, agente aduanal y NOM superan el presupuesto.
- Ruta recomendada: **distribuidor local + preventa + una unidad de demostración**.
- La importación por courier (1-3 piezas) sirve para **validar producto**, no para surtir.
- Presencia digital mínima: WhatsApp Business, Instagram/Facebook, Google Maps y
  una página de catálogo simple.

## Contenido del manual

**Decisión y validación**
[0. Por qué no importar con USD 2,000](./manual.md#0-la-decisión-más-importante-no-importes-desde-china-con-usd-2000) ·
[3. Validación en Metepec, Toluca y CDMX](./manual.md#3-validación-en-metepec-toluca-y-cdmx) ·
[13. Plan de 90 días](./manual.md#13-plan-de-lanzamiento-en-90-días) ·
[14. Riesgos](./manual.md#14-riesgos-y-mitigación) ·
[15. KPIs](./manual.md#15-kpis)

**Producto y cumplimiento**
[1. El producto](./manual.md#1-el-producto-qué-vendes-realmente) ·
[4. Diseño y pruebas](./manual.md#4-producto-y-desarrollo) ·
[5. Seguridad y NOM-050](./manual.md#5-seguridad-normativa-y-etiquetado-en-méxico) ·
[6. El combustible](./manual.md#6-el-combustible-bioetanol)

**Operación y crecimiento**
[2. Modelo de negocio](./manual.md#2-modelo-de-negocio-para-méxico) ·
[7. Importación](./manual.md#7-importación-a-méxico-cómo-hacerlo) ·
[8. Proveedores](./manual.md#8-proveedores-dónde-conseguir-producto) ·
[9. Marca y ventas](./manual.md#9-marca-marketing-y-ventas) ·
[10. Operaciones y postventa](./manual.md#10-operaciones-y-postventa) ·
[11. Finanzas](./manual.md#11-finanzas-y-precios) ·
[12. Legal y fiscal](./manual.md#12-legal-y-fiscal-en-metepec)

**Referencia**
[16. Checklists](./manual.md#16-checklists) ·
[17. Preguntas para afinar el plan](./manual.md#17-preguntas-para-afinar-el-plan) ·
[Glosario](./manual.md#glosario) ·
[Fuentes](./manual.md#anexo-fuentes-y-referencias)

## Otros documentos del proyecto

| Documento | Para qué sirve |
|---|---|
| [Guía del negocio por ensamble](./manual_negocio_chimeneas_bioetanol_es.md) | Versión sencilla del plan si la familia diseña y arma su propia chimenea. |
| [Kit de trabajo del PMV](./kit_inicio_negocio_bioetanol_es.md) | Hojas para llenar: entrevistas, proveedores, prototipo, costos e incidentes. |
| [Manual de marca (PDF)](./marca/manual_de_marca_aura_chimeneas.pdf) | Colores, tipografía, logotipo, tono, elementos web y lista de pendientes. |
| [Sitio muestra](./sitio-muestra-metepec/) | Prototipo visual de la página web (concepto en desarrollo, no vende). |

### Regenerar el manual de marca

El PDF se crea con [`marca/generar_manual_marca.py`](./marca/generar_manual_marca.py)
y las tipografías de `marca/fuentes/` (licencia OFL). Cuando se decida un pendiente,
actualiza la lista `PENDIENTES` del script y vuelve a generarlo:

```bash
python3 -m venv /tmp/venv-marca && /tmp/venv-marca/bin/pip install "reportlab==4.2.5"
/tmp/venv-marca/bin/python marca/generar_manual_marca.py
```

`reportlab` 4.2.5 funciona con el Python 3.9 de macOS; versiones más nuevas piden 3.10+.

## Estado y vigencia

- Edición: México 2026 (Metepec, Estado de México).
- Datos sensibles al tiempo: arancel 35% (vigente 1/1/2026), tasa global de courier
  33.5% (desde 15/8/2025), tipo de cambio supuesto 18.5 MXN/USD y Reglamento de la
  Ley de Biocombustibles (DOF 3/10/2025). Reconfírmalos antes de cada operación.
- Última recomendación del manual: primero **vender una chimenea con llama real**;
  importar solo cuando existan 3-5 ventas y margen comprobado.

## Contribuir

Abre un issue o pull request. Si corriges una cifra regulatoria, incluye la fuente
(DOF, SAT, ANAM, SENER) y la fecha de consulta.
