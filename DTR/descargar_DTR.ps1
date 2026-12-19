# Descarga los documentos de DTR en Descargas\DTR, clasificados por tema.
# Uso: clic derecho sobre este archivo > "Ejecutar con PowerShell", o doble clic en DESCARGAR_DTR.bat
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$base = Join-Path ([Environment]::GetFolderPath('UserProfile')) 'Downloads\DTR'
$docs = @(
    @('01_Extensionismo','FAO_2016_Asistencia_tecnica_y_extension_rural_participativa_ALC.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/20ff2eea-f175-4a43-b9fc-e20049313a92/content'),
    @('01_Extensionismo','FAO_2016_Estrategias_reformas_e_inversiones_extension_rural_America_del_Sur.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/f39e608a-3451-4301-a60e-64984d19ff1a/content'),
    @('01_Extensionismo','FAO_2022_Papel_de_la_extension_en_gestion_forestal_sostenible_Mexico.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/7de11d06-d86d-4f09-b57f-bce64d7ed33e/content'),
    @('02_Gestion_territorial','FAO_2007_Desarrollo_territorial_rural.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/c855bd32-6ca7-4662-ab42-720763288a6c/content'),
    @('02_Gestion_territorial','FAO_2019_Desarrollo_territorial_rural_en_ALC.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/5a5ad0e6-bf28-4d66-a09d-0ce8932a81c8/content'),
    @('02_Gestion_territorial','FAO_2020_Desarrollo_territorial_con_la_gente.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/e0261e69-e95b-4809-93fa-9039b3955793/content'),
    @('02_Gestion_territorial','FAO_2016_Desarrollo_territorial_innovacion_y_comunicacion_rural.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/8eca8ffc-0639-4c21-aaff-802f51ca0d89/content'),
    @('02_Gestion_territorial','FAO_2015_Iniciativa_regional_agricultura_familiar_y_DRT.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/32ed67a7-c46e-41f0-b467-85298f8582b2/content'),
    @('03_Metodologias_y_manuales','FAO-SAGARPA_2015_Metodologia_PESA_Mexico_Manual_agentes_desarrollo_rural.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/1a838969-bd77-4c67-b0d4-353ddf42db08/content'),
    @('03_Metodologias_y_manuales','FAO_2013_DTPN_Facilitacion_para_la_gobernanza_territorial.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/dab8c0f5-be94-45a5-8293-60c804c9023a/content'),
    @('03_Metodologias_y_manuales','FAO_2013_Enfoque_territorial_participativo.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/7e96bfd5-76f9-4a48-9dfc-6331e24cf656/content'),
    @('03_Metodologias_y_manuales','FAO_2009_Guia_escuelas_de_campo_para_facilitadores_extension.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/73ba262a-0e22-4dc7-a034-0e6aa58d7d36/content'),
    @('03_Metodologias_y_manuales','FAO_2011_Guia_para_el_establecimiento_de_escuelas_de_campo.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/a8922b27-23b6-4cdd-bdfc-16049ddf4fe5/content'),
    @('03_Metodologias_y_manuales','FAO_2015_Guia_escuelas_de_campo_sistemas_silvopastoriles.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/c8bfd244-ef47-448e-b16a-8f7ee3708c4a/content'),
    @('03_Metodologias_y_manuales','FAO_2022_Guia_escuelas_de_campo_seguridad_alimentaria_y_nutricional.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/28bec0da-1b91-468a-98cd-631291f65970/content'),
    @('04_Politicas_y_evaluaciones','FAO_2013_Pobreza_rural_y_politicas_publicas_ALC.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/9187ae4f-5ffa-431f-9e52-6c6280a8c9de/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Experiencias_del_PESA_en_Mexico.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/e59dc144-b8f4-44d6-9f69-d483e107becc/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2017_15_anos_de_PESA.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/3c0a557b-2caa-4735-945c-5c5fb1b7abc2/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_1.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/db3e1d32-0e52-457c-9fe9-54d174d5621f/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_2.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/8dfca141-d1bc-49cc-a527-2e3b85d7e683/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_3.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/04cd5039-0c3d-4c60-848f-c9e38bb8fb9a/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_4_Seguridad_alimentaria.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/ddb664e0-2f6f-4273-bfc1-9cf1686f8970/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_5.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/9e4f6fe3-7b87-43c9-883d-4b9188256bae/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2014_Diplomado_promocion_comunitaria_Manual_6.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/70fe1961-8dea-4081-b6f9-b5da44b79bc9/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2008_Diagnostico_rural_participativo_y_planificacion_comunitaria.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/b2102b42-0736-42c0-a996-753b9885e319/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2012_Modelo_intervencion_SAN_nivel_municipal.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/f03f8f43-d363-4b1d-83d1-854933af48dd/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2022_Gestion_municipal_SAN_y_agricultura_familiar.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/ce843e92-bc21-4240-b248-ed94753c2502/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2012_Escala_ELCSA_seguridad_alimentaria.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/a14d12d0-db25-4356-a33d-f89dbeeebb09/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2013_Panorama_SAN_Mexico_2012.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/fdbdd9b0-0799-418b-9327-cd6b98fcadaf/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2004_Guia_metodologica_de_sistematizacion.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/27cb47b2-8a89-46de-8c09-257d64d464d8/content'),
    @('05_Planeacion_ESAN_y_planes','FAO_2012_Plan_gestion_comunitario_territorial_Huanaco_Millao.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/d4fcbb4f-7bf8-4743-a624-3960c3555d7b/content'),
    @('01_Extensionismo','OCDE-SAGARPA_2011_Analisis_del_extensionismo_agricola_en_Mexico.pdf','https://www.gob.mx/cms/uploads/attachment/file/345321/FINAL_Extension_Paper_Spanish_Version_03_Sep_2011.pdf'),
    @('01_Extensionismo','SAGARPA_Boletin_1_Que_son_los_CECS.pdf','https://www.gob.mx/cms/uploads/attachment/file/157819/boletin_cecs_1.pdf'),
    @('01_Extensionismo','INCA_Rural_2021_Informe_avance_Programa_Institucional_2020.pdf','https://www.gob.mx/cms/uploads/attachment/file/655716/Informe_Avance_y_Resultados_2020_INCA_Rural_VF.pdf'),
    @('03_Metodologias_y_manuales','SAGARPA_Lineamientos_operativos_UTE_gestion_de_modelos.pdf','https://www.gob.mx/cms/uploads/attachment/file/345205/LINEAMIENTOS_OPERATIVOS_UTE_GESTION_DE_MODELOS.pdf'),
    @('03_Metodologias_y_manuales','SAGARPA_2012_Lineamientos_operativos_UTEP.pdf','https://www.gob.mx/cms/uploads/attachment/file/345209/LINEAMIENTOS_OPERATIVOS_UTEP_2012.pdf'),
    @('04_Politicas_y_evaluaciones','SAGARPA-FAO_2014_Componente_capacidades_y_extensionismo_Informe_final_2013.pdf','https://www.gob.mx/cms/uploads/attachment/file/273451/140702_PDCITyER_Ver_Informe_Final_2013.pdf'),
    @('04_Politicas_y_evaluaciones','SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Edomex.pdf','https://www.gob.mx/cms/uploads/attachment/file/351731/An_lisis_de_procesos_del_Componente_de_Extensionismo_2016.pdf'),
    @('04_Politicas_y_evaluaciones','SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Chiapas.pdf','https://www.gob.mx/cms/uploads/attachment/file/351091/ANALISIS_DE_PROCESOS_2016-17_CE_CHIAPAS_.pdf'),
    @('04_Politicas_y_evaluaciones','CONEVAL-Chapingo_2022_Evaluacion_procesos_Produccion_para_el_Bienestar.pdf','https://www.gob.mx/cms/uploads/attachment/file/783232/EvProcesos_S293-PpB_Informe_final.pdf'),
    @('04_Politicas_y_evaluaciones','SADER_2026_Reglas_de_operacion_Produccion_para_el_Bienestar.pdf','https://www.gob.mx/cms/uploads/attachment/file/1046462/2026_Acuerdo_de_Reglas_de_op_Programa_de_Producci_n_para_el_Bienestar_de_AGRICULTURA.pdf'),
    @('04_Politicas_y_evaluaciones','SADER_2026_Programa_sectorial_2025-2030_avance.pdf','https://www.gob.mx/cms/uploads/attachment/file/1101282/08-PS-SADER.pdf'),
    @('01_Extensionismo','IICA_2017_DVE-ATER_Desempeno_vision_estrategia_servicios_ATER.pdf','https://core.ac.uk/download/401612893.pdf'),
    @('01_Extensionismo','IICA_2018_Estrategias_y_mecanismos_oferta_demanda_servicios_AF.pdf','https://core.ac.uk/download/401609859.pdf'),
    @('01_Extensionismo','IICA_2013_Buenas_practicas_de_extension_productores_de_cafe.pdf','https://core.ac.uk/download/401609437.pdf'),
    @('02_Gestion_territorial','IICA_2005_Construyendo_el_DRS_en_los_territorios_de_Mexico.pdf','https://core.ac.uk/download/401611077.pdf'),
    @('02_Gestion_territorial','IICA_2003_El_enfoque_territorial_del_desarrollo_rural.pdf','https://core.ac.uk/download/401608569.pdf'),
    @('03_Metodologias_y_manuales','IICA_2017_SiGET_4_Tareas_estrategicas_gestion_territorios_rurales.pdf','https://core.ac.uk/download/401611992.pdf'),
    @('03_Metodologias_y_manuales','IICA_2017_SiGET_5_Tareas_operativas_gestion_social_territorios.pdf','https://core.ac.uk/download/401609577.pdf'),
    @('01_Extensionismo','RIMISP_2018_Modelo_intervencion_extensionismo_pequenos_productores.pdf','https://rimisp.org/wp-content/files_mf/1550600504MODELODEINTERVENCI%C3%93NDEEXTENSIONISMODESARROLLODECAPACIDADESYASOCIATIVIDADPARAPEQUE%C3%91OSPRODUCTORES.pdf'),
    @('02_Gestion_territorial','IICA_2003_Desarrollo_rural_sostenible_enfoque_territorial_sinopsis.pdf','https://rimisp.org/wp-content/files_mf/1363090397echeverri_et_al_2003_enfoque_territorial_2_rimisp_Cardumen.pdf'),
    @('02_Gestion_territorial','RIMISP_2004_Schejtman_Berdegue_Desarrollo_territorial_rural.pdf','https://rimisp.org/wp-content/files_mf/files_mf/135905334118.pdf'),
    @('02_Gestion_territorial','RIMISP_2009_Catastro_politicas_DTR_Mexico.pdf','https://rimisp.org/wp-content/files_mf/1366377516N28_2009_SoberanesBurgin_catastropoliticasterritorialruralMexico1.pdf'),
    @('02_Gestion_territorial','CIDES-RIMISP_2009_Enfoques_de_desarrollo_territorial_y_rural.pdf','https://rimisp.org/wp-content/files_mf/13593787401.pdf'),
    @('02_Gestion_territorial','IICA-INCA_Rural-RedGTD_2011_Seguimiento_Estrategia_Desarrollo_Territorial.pdf','https://cenida.una.edu.ni/relectronicos/REE50G633.pdf'),
    @('02_Gestion_territorial','IICA_2006_Politicas_para_la_prosperidad_rural.pdf','https://cenida.una.edu.ni/relectronicos/REE50R696.pdf'),
    @('02_Gestion_territorial','GyPP_2018_Redes_de_conocimiento_gestion_territorial_Red_GTD.pdf','https://www.scielo.org.mx/j/gpp/a/QjCLm4nybtBt5rfDVgqhMKb/?lang=es&format=pdf&ilang=es'),
    @('02_Gestion_territorial','GyPP_2015_Estructura_institucional_EDTR_Parana_Huamantla.pdf','https://www.scielo.org.mx/pdf/gpp/v24n2/v24n2a4.pdf'),
    @('02_Gestion_territorial','Ager_2020_Gobernanza_y_ADR_en_el_PESA.pdf','https://www.redalyc.org/journal/296/29662606007/29662606007.pdf'),
    @('02_Gestion_territorial','CAN_2012_Modelos_desarrollo_rural_enfoque_territorial.pdf','https://www.comunidadandina.org/StaticFiles/2012112617410modelo_desarrollo_rural.pdf'),
    @('01_Extensionismo','IICA_2026_Extension_rural_digital_MERCOSUR.pdf','https://centrocompetencias.iica.int/caja_herramientas_ater/estudio-extension-rural-digital.pdf'),
    @('05_Planeacion_ESAN_y_planes','CIMEXUS_2019_Implementacion_PESA_Mexico_y_Guatemala.pdf','https://dialnet.unirioja.es/descarga/articulo/7068303.pdf'),
    @('05_Planeacion_ESAN_y_planes','Oaxaca_2008_PMDRS_San_Francisco_Ozolotepec.pdf','https://www.finanzasoaxaca.gob.mx/pdf/inversion_publica/pmds/08_10/148.pdf'),
    @('05_Planeacion_ESAN_y_planes','CONEVAL_2015_Diseno_de_evaluacion_PESA.pdf','https://www.coneval.org.mx/EvaluacionDS/PP/Politicas/TemasEstrategicos/Documents/Evaluacion_Seguridad_Alimentaria.pdf'),
    @('05_Planeacion_ESAN_y_planes','Tlaxcala_2016_Evaluacion_integral_PESA_2015.pdf','https://evaluacion.tlaxcala.gob.mx/images/stories/documentos/evalua/evaluaciones/ef15/pesa_ef15.pdf'),
    @('05_Planeacion_ESAN_y_planes','EconomiaActual_2017_PESA_ante_recorte_presupuestal.pdf','https://economia.uaemex.mx/images/REVISTA%20ECONOMIA%20ACTUAL/Ano10/numero1/EA2017-101_Fredyd_Liliana.pdf'),
    @('03_Metodologias_y_manuales','FAO_2005_DTPN_Desarrollo_territorial_participativo_y_negociado.pdf','https://openknowledge.fao.org/server/api/core/bitstreams/f255b779-a347-49e9-92d4-b25efe175722/content')
)
$ok = 0; $fallas = @()
$ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36'
foreach ($d in $docs) {
    $dir = Join-Path $base $d[0]
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $dest = Join-Path $dir $d[1]
    if ((Test-Path $dest) -and ((Get-Item $dest).Length -gt 10000)) { Write-Host "Ya existe: $($d[1])"; $ok++; continue }
    Write-Host "Descargando: $($d[1])"
    try {
        Invoke-WebRequest -Uri $d[2] -OutFile $dest -UserAgent $ua -UseBasicParsing -TimeoutSec 300
        $head = [System.IO.File]::ReadAllBytes($dest)[0..3]
        if ([System.Text.Encoding]::ASCII.GetString($head) -ne '%PDF') { throw 'El sitio no devolvio un PDF' }
        $ok++
    } catch {
        Write-Host "  FALLO: $($_.Exception.Message)" -ForegroundColor Yellow
        if (Test-Path $dest) { Remove-Item $dest -Force }
        $fallas += "$($d[1])  ->  $($d[2])"
    }
}
$log = Join-Path $base 'fallidos.txt'
if ($fallas.Count -gt 0) { $fallas | Out-File -FilePath $log -Encoding utf8 } elseif (Test-Path $log) { Remove-Item $log }
Write-Host ""
Write-Host "Listo: $ok de $($docs.Count) documentos en $base" -ForegroundColor Green
if ($fallas.Count -gt 0) { Write-Host "No se pudieron bajar $($fallas.Count). Estan en fallidos.txt" -ForegroundColor Yellow }
Read-Host "Presiona Enter para cerrar"
