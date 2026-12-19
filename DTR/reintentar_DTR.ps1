# Reintento de los documentos que fallaron. Usa curl.exe (incluido en Windows 10/11)
# y, si falla, Invoke-WebRequest con TLS 1.2/1.3. Doble clic en REINTENTAR_DTR.bat
$ErrorActionPreference = 'Continue'
try { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 -bor [Net.SecurityProtocolType]::Tls13 } catch { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 }
$base = Join-Path ([Environment]::GetFolderPath('UserProfile')) 'Downloads\DTR'
$ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
$docs = @(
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
    @('05_Planeacion_ESAN_y_planes','EconomiaActual_2017_PESA_ante_recorte_presupuestal.pdf','https://economia.uaemex.mx/images/REVISTA%20ECONOMIA%20ACTUAL/Ano10/numero1/EA2017-101_Fredyd_Liliana.pdf')
)
function Es-PDF($f) { if (-not (Test-Path $f)) { return $false }; $b = [System.IO.File]::ReadAllBytes($f); if ($b.Length -lt 5000) { return $false }; return ([System.Text.Encoding]::ASCII.GetString($b[0..3]) -eq '%PDF') }
$ok = 0; $fallas = @()
foreach ($d in $docs) {
    $dir = Join-Path $base $d[0]; New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $dest = Join-Path $dir $d[1]
    if (Es-PDF $dest) { Write-Host "Ya existe: $($d[1])"; $ok++; continue }
    Write-Host "Descargando: $($d[1])"
    $motivo = ''
    # Intento 1: curl.exe sin revisar revocacion del certificado (falla comun en sitios de gobierno)
    if (Get-Command curl.exe -ErrorAction SilentlyContinue) {
        $out = & curl.exe -L -s -S --ssl-no-revoke --retry 2 --connect-timeout 30 -A $ua -H "Accept: application/pdf,*/*" -e $d[2] -o $dest $d[2] 2>&1
        if (Es-PDF $dest) { $ok++; continue } else { $motivo = "curl: $out" }
    }
    # Intento 2: Invoke-WebRequest
    try {
        Invoke-WebRequest -Uri $d[2] -OutFile $dest -UserAgent $ua -UseBasicParsing -MaximumRedirection 10 -TimeoutSec 300
        if (Es-PDF $dest) { $ok++; continue } else { $motivo += " | el sitio devolvio una pagina, no un PDF (posible verificacion anti-bots)" }
    } catch { $motivo += " | IWR: $($_.Exception.Message)" }
    if (Test-Path $dest) { Remove-Item $dest -Force }
    Write-Host "  FALLO: $motivo" -ForegroundColor Yellow
    $fallas += "$($d[1])  ->  $($d[2])`r`n    motivo: $motivo"
}
$log = Join-Path $base 'fallidos_reintento.txt'
if ($fallas.Count -gt 0) { $fallas | Out-File -FilePath $log -Encoding utf8 } elseif (Test-Path $log) { Remove-Item $log }
Write-Host ""; Write-Host "Listo: $ok de $($docs.Count) documentos." -ForegroundColor Green
if ($fallas.Count -gt 0) { Write-Host "Fallaron $($fallas.Count); el motivo esta en fallidos_reintento.txt. Bajalos a mano desde el navegador." -ForegroundColor Yellow }
Read-Host "Presiona Enter para cerrar"
