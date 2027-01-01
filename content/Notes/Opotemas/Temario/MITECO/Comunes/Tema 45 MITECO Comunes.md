
#### Información geográfica: conceptos, estándares, infraestructuras de datos espaciales y marco normativo

La **información geográfica** (o información geoespacial) es aquella información relativa a fenómenos directa o indirectamente asociados con una localización respecto a la Tierra, integrando una **componente espacial o geométrica** (coordenadas geográficas o proyectadas sobre un sistema geodésico de referencia) y una **componente temática o alfanumérica** (atributos descriptivos) en un instante temporal determinado.

- **Sistemas de referencia geodésicos y modelos de datos**:

	1. **Sistema Geodésico de Referencia Oficial en España** (**Real Decreto 1071/2007, de 27 de julio**). Establece el sistema **ETRS89** (*European Terrestrial Reference System 1989*) como sistema de referencia geodésico oficial en España para la referenciación geográfica y cartográfica en el ámbito de la Península Ibérica y las Illes Balears (y el sistema **REGCAN95** en el archipiélago canario, ambos compatibles con el sistema mundial **WGS84** utilizado por los satélites GPS), adoptando el elipsoide GRS80, las coordenadas geográficas (longitud y latitud) para escalas pequeñas y el sistema de proyección cartográfica **UTM** (*Universal Transverse Mercator*, husos 28, 29, 30 y 31) para escalas iguales o menores a 1:500.000.

	2. **Modelos de representación en los Sistemas de Información Geográfica (SIG / GIS)**. La información espacial se estructura digitalmente en **modelo vectorial** (representación discreta de objetos mediante **puntos, líneas y polígonos** asociados a tablas de atributos y relaciones topológicas, en formatos estándar como *Shapefile*, *GeoPackage* o *GeoJSON*) y **modelo ráster** (matriz regular de celdas o píxeles que almacenan valores continuos de altitud, temperatura, reflectancia o usos del suelo, en formatos como *GeoTIFF*, *NetCDF* o *COG —Cloud Optimized GeoTIFF—*).

- **Marco jurídico de interoperabilidad: Directiva INSPIRE, LISIGE y PNT**:

	1. **Directiva 2007/2/CE (Directiva INSPIRE)** y **Ley 14/2010, de 5 de julio, sobre las infraestructuras y los servicios de información geográfica en España (LISIGE)**. Establecen las reglas comunes de interoperabilidad, metadatos, servicios en red (localización, visualización —WMS/WMTS—, descarga —WFS/WCS— y transformación) y compartición gratuita de datos espaciales entre Administraciones Públicas europeas en **treinta y cuatro temas de datos espaciales** agrupados en tres anexos (incluyendo espacios protegidos, hidrografía, ocupación del suelo, elevaciones, geología, hábitats y biotopos, distribución de especies, instalaciones industriales y zonas sujetas a ordenación o riesgos naturales).

	2. **Plan Nacional de Observación del Territorio (PNOT)** y **Sistema Cartográfico Nacional** (**Real Decreto 1545/2007**). Coordinados por el **Instituto Geográfico Nacional (IGN)** y el **Centro Nacional de Información Geográfica (CNIG)** junto con las Comunidades Autónomas y Departamentos ministeriales (destacando el **MITECO** y el **MAPA**), integran programas colaborativos de cobertura nacional como el **Plan Nacional de Ortofotografía Aérea (PNOA)**, el **PNOA-LiDAR**, el **Sistema de Información sobre Ocupación del Suelo de España (SIOSE)** y la **Infraestructura de Datos Espaciales de España (IDEE)**.

#### Fuentes de observación remota (ortofotos, teledetección y LiDAR) y toma de datos con GPS / GNSS

La captura de datos geográficos se apoya en técnicas de **observación remota** (sensores pasivos y activos embarcados en satélites, aeronaves tripuladas o drones/UAS) y en el **posicionamiento directo sobre el terreno** mediante sistemas globales de navegación por satélite:

- **1. Ortofotografía aérea y satelital (Ortofotos)**:

	1. **Concepto técnico**. Una **ortofoto** es una imagen fotográfica aérea o espacial que ha sido sometida a un proceso fotogramétrico de **rectificación diferencial (ortorrectificación)** mediante un **Modelo Digital de Elevaciones (MDE)** y parámetros de orientación interna y externa del sensor para corregir las distorsiones geométricas debidas a la perspectiva cónica de la cámara, la inclinación del sensor y el relieve del terreno. Como resultado, presenta una **escala uniforme en toda su superficie** (proyección ortogonal equivalente a un mapa topográfico), permitiendo medir directamente distancias reales, ángulos, rumbos y superficies con rigor métrico.

	2. **Plan Nacional de Ortofotografía Aérea (PNOA-Imagen)**. Programa cooperativo iniciado en 2004 entre la Administración General del Estado y las Comunidades Autónomas que garantiza la cobertura completa de España con ortofotos digitales multiespectrales (bandas visibles RGB e infrarrojo cercano —IRC—) de **alta resolución espacial** (tamaño de píxel entre **15 cm y 25 cm**, llegando a 10 cm en zonas urbanas/costeras) renovadas en ciclos trienales.

- **2. Teledetección espacial y aerotransportada**:

	1. **Concepto y resolución de los sensores**. La **teledetección (*remote sensing*)** es la ciencia y técnica de adquirir información sobre la superficie terrestre y los océanos sin contacto físico directo mediante la detección y registro de la radiación electromagnética emitida o reflejada por las cubiertas terrestres. Los sensores se dividen en **pasivos** (registran la radiación solar reflejada en el espectro visible, infrarrojo cercano —NIR— e infrarrojo de onda corta —SWIR—, o la energía térmica emitida en el infrarrojo térmico —TIR—, abarcando sensores multiespectrales e hiperespectrales) y **activos** (emiten su propia señal energética y miden su retorno, destacando el **Radar de Apertura Sintética —SAR—**, capaz de operar día y noche y atravesar la cobertura nubosa). Todo sistema de teledetección se caracteriza por cuatro resoluciones: **espacial** (tamaño mínimo del píxel en tierra), **espectral** (número y anchura de bandas electromagnéticas), **radiométrica** (sensibilidad para discriminar niveles de intensidad de energía) y **temporal** (tiempo de revisita sobre un mismo punto).

	2. **Índices espectrales aplicados al medio ambiente**. La combinación matemática de bandas espectrales permite monitorizar parámetros biofísicos clave: el **NDVI** (*Normalized Difference Vegetation Index*, basado en el contraste entre el rojo visible y el infrarrojo cercano) para evaluar el vigor fotosintético, biomasa y estrés hídrico de la vegetación; el **NBR** (*Normalized Burn Ratio*) para cartografiar áreas quemadas y severidad de incendios forestales; el **NDWI** (*Normalized Difference Water Index*) para delimitar láminas de agua y humedad; o índices de clorofila-a y turbidez en aguas continentales y marinas.

- **3. Tecnología LiDAR (*Light Detection and Ranging*)**:

	1. **Principio de funcionamiento**. Es un sistema activo de teledetección láser (aerotransportado —ALS—, terrestre —TLS— o embarcado en drones) que emite pulsos láser de alta frecuencia hacia la superficie terrestre y mide con extrema precisión el tiempo transcurrido hasta el retorno de cada eco reflejado, integrando un receptor GNSS diferencial y una unidad de medición inercial (IMU) para obtener una **nube de puntos tridimensional $(X, Y, Z)$ georreferenciada**, clasificada según la naturaleza de cada retorno (suelo desnudo, vegetación baja, media y alta, edificaciones, agua o tendidos eléctricos).

	2. **Productos derivados y cobertura nacional (PNOA-LiDAR)**. A partir de los primeros y últimos retornos de la nube de puntos LiDAR (con densidades de 0,5 a más de 14 puntos/m² en las sucesivas coberturas nacionales del PNOA-LiDAR) se obtienen con precisión submétrica el **Modelo Digital del Terreno (MDT)** (superficie desnuda del terreno sin vegetación ni construcciones, esencial para modelización hidrológica e hidráulica de zonas inundables y flujo preferente), el **Modelo Digital de Superficies (MDS)** (incluye copas de árboles y edificios) y el **Modelo Digital de Altura de la Vegetación (MDAV = MDS - MDT)**, que permite estimar variables dasométricas forestales (altura dominante, fracción de cabida cubierta, estructura vertical del combustible y volumen de biomasa) y controlar la dinámica geomorfológica costera.

- **4. Toma de datos sobre el terreno con GPS / GNSS**:

	1. **Sistemas Globales de Navegación por Satélite (GNSS)**. Conjunto de constelaciones satelitales que determinan la posición tridimensional $(X, Y, Z)$, velocidad y tiempo exacto de un receptor mediante trilateración de señales radioeléctricas codificadas: **GPS** (NAVSTAR, Estados Unidos), **Galileo** (sistema civil de alta precisión de la Unión Europea), **GLONASS** (Rusia) y **BeiDou** (China).
	
	2. **Técnicas de captura y precisión en campo**. Según las exigencias técnicas del trabajo ambiental se emplean receptores **navegadores autónomos** (precisión métrica de 2 a 5 m, útiles para inventarios generales y seguimiento de fauna), receptores con correcciones diferenciales satelitales **SBAS / EGNOS** (precisión submétrica de 0,5 a 1 m) y equipos **GNSS geodésicos de doble/multifrecuencia con corrección diferencial en tiempo real (RTK / NTRIP)** apoyados en las redes de estaciones permanentes (como la Red Geodésica Nacional de Estaciones de Referencia GNSS —ERGNSS— del IGN), que alcanzan **precisión centimétrica (1-3 cm)** indispensable para el **apeo y deslinde del dominio público hidráulico y marítimo-terrestre**, el replanteo de parcelas permanentes del Inventario Forestal Nacional, la topografía de detalle y la delimitación jurídica de espacios protegidos.

#### El Programa Copernicus de la Unión Europea

Regulado en el [Reglamento (UE) 2021/696](https://www.google.com/goto?url=CAESfAHEIkXXSg35NipI859pe6SLI1h1Eou00nzRaRAeU3Cj3UJmjzNbk0HZ4Z-b4X_ZwQTviTiBfYgpxSyvPTh0MRIrocctgrkzldJSI82IZwYEki1Ash5yaOsOC5GZdBmgQELCHA0O55s6LenZtwbbATS8hPZTZjMh3khrOyc) **del Parlamento Europeo y del Consejo, de 28 de abril de 2021, por el que se crean el Programa Espacial de la Unión y la Agencia de la Unión Europea para el Programa Espacial (EUSPA)** (sucesor del Reglamento (UE) 377/2014 y de la antigua iniciativa GMES), **Copernicus** es el **programa europeo de observación y monitorización de la Tierra**, liderado por la Comisión Europea en asociación con la **Agencia Espacial Europea (ESA)**, la **Organización Europea para la Explotación de Satélites Meteorológicos (EUMETSAT)**, el **Centro Europeo de Previsiones Meteorológicas a Plazo Medio (ECMWF)**, **Mercator Ocean International**, la **Agencia Europea de Medio Ambiente (AEMA)** y el **Centro Común de Investigación (JRC)**.

- **Principio de política de datos**: Todos los datos satelitales y productos de información generados por Copernicus se ponen a disposición de las Administraciones Públicas, la comunidad científica, las empresas y la ciudadanía bajo una **política de acceso pleno, abierto y gratuito (_full, free and open access_)**, constituyendo además uno de los conjuntos de datos de alto valor prioritarios de la Unión Europea.

- **Los tres componentes estructurales de Copernicus**:

	1. **Componente Espacial (Constelación de satélites Sentinel y misiones participantes)**. Formado por las familias de satélites **Sentinel** diseñadas específicamente para Copernicus (complementadas por misiones contribuyentes nacionales y comerciales y las nuevas misiones de expansión como CO2M, CHIME o LSTM):
	
		- **Sentinel-1**: Constelación de satélites de **radar de apertura sintética (SAR en banda C)** que proporcionan imágenes todo tiempo, día y noche, fundamentales para vigilancia marítima, detección de vertidos de hidrocarburos, inundaciones, subsidencia del terreno y humedad del suelo.

		- **Sentinel-2**: Constelación de satélites **ópticos multiespectrales de alta resolución espacial (10 m, 20 m y 60 m)** con 13 bandas espectrales (visible, borde del rojo, infrarrojo cercano y SWIR) y alta frecuencia de revisita (cada 5 días), esenciales para seguimiento de agricultura, bosques, ecosistemas terrestres, incendios, aguas interiores y zonas costeras.

		- **Sentinel-3**: Constelación multi-instrumento (altímetro radar, radiómetros ópticos y térmicos) dedicada a la **vigilancia oceánica y terrestre a escala global** (temperatura superficial del mar y tierra, color del océano, nivel del mar, hielo marino y calidad de grandes masas de agua).

		- **Sentinel-4 y Sentinel-5 / Sentinel-5P (Precursor)**: Instrumentos espectrómetros dedicados exclusivamente a la **monitorización de la composición atmosférica y calidad del aire** (ozono troposférico y estratosférico, dióxido de nitrógeno, dióxido de azufre, monóxido de carbono, formaldehído, metano y aerosoles).

		- **Sentinel-6**: Satélites de **altimetría radar de alta precisión** dedicados a medir con exactitud milimétrica la **elevación del nivel global de los océanos** y los estudios climáticos oceánicos.

	2. **Componente _In Situ_**. Red de sensores terrestres, marinos y aerotransportados (estaciones meteorológicas, mareógrafos, boyas oceanográficas, estaciones de aforo hidrológico, redes de calidad del aire e inventarios cartográficos nacionales como los del IGN y AEMET) necesarios para calibrar, validar y complementar las observaciones satelitales.
	
	3. **Componente de Servicios (los seis Servicios Temáticos de Copernicus)**. Transforman los datos satelitales e _in situ_ en productos operativos de valor añadido listos para la toma de decisiones:
	
		- **Servicio de Vigilancia Terrestre (CLMS)**: Cobertura y usos del suelo (_CORINE Land Cover_), fenología y productividad de la vegetación, humedad del suelo, nieve y glaciares, y dinámica costera.
	
		- **Servicio de Vigilancia Marina (CMEMS)**: Análisis y predicciones oceanográficas físicas y biogeoquímicas (corrientes, salinidad, temperatura, oleaje, clorofila, oxígeno y hielo marino).
	
		- **Servicio de Vigilancia Atmosférica (CAMS)**: Análisis y previsiones diarias de calidad del aire, ozono estratosférico, radiación solar, emisiones globales y transporte de polvo sahariano y humo de incendios.
	
		- **Servicio de Cambio Climático (C3S)**: Reanálisis climáticos globales y regionales (ERA5), indicadores climáticos esenciales y proyecciones estacionales y a largo plazo.
	
		- **Servicio de Gestión de Emergencias (CEMS)**: Cartografía rápida de emergencia bajo demanda ante desastres naturales o antropogénicos (**incendios forestales** mediante el sistema europeo **EFFIS**, **inundaciones** mediante el sistema **EFAS**, terremotos, erupciones volcánicas y crisis humanitarias) y evaluación de daños post-evento.
		- **Servicio de Seguridad**: Apoyo a la vigilancia de fronteras, vigilancia marítima (con EMSA y Frontex) y acción exterior de la Unión.

#### Aplicación de la información geográfica y Copernicus a las políticas ambientales

La integración de los Sistemas de Información Geográfica (SIG), la teledetección, el LiDAR, el GNSS y el Programa Copernicus constituye hoy una herramienta operativa indispensable en todas las políticas ambientales en España y la Unión Europea:

- **1. Conservación de la biodiversidad, espacios naturales protegidos y gestión forestal**:

    1. Delimitación cartográfica oficial de los espacios de la **Red Natura 2000** (LIC/ZEC y ZEPA), **Parques Nacionales** y la **Red de Áreas Marinas Protegidas (RAMPE)**, así como la planificación de corredores ecológicos de la **Estrategia Nacional de Infraestructura Verde**.

    2. Elaboración y actualización continua del **Mapa Forestal de España (MFE25)** y apoyo al **Inventario Forestal Nacional (IFN)** mediante fotointerpretación de ortofotos PNOA y métricas estructurales de altura y biomasa derivadas de **PNOA-LiDAR**.

    3. **Prevención, seguimiento y restauración de incendios forestales**: Cartografía en tiempo real de focos activos y perímetros quemados mediante Sentinel-2, Sentinel-3 y el sistema **EFFIS** de Copernicus, evaluación de la severidad del fuego (índice NBR) para priorizar actuaciones urgentes de control de la erosión y vigilancia del cumplimiento de la prohibición de cambio de uso forestal durante treinta años (art. 50 de la Ley 43/2003 de Montes).

- **2. Gestión del dominio público hidráulico, riesgos de inundación y sequías**:

	1. Delimitación técnica de cauces, **zonas de servidumbre (5 m) y policía (100 m)**, **zona de flujo preferente** (avenida de 100 años) y **zonas inundables** (avenida de 500 años) en el **Sistema Nacional de Cartografía de Zonas Inundables (SNCZI)** utilizando Modelos Digitales del Terreno de alta precisión **PNOA-LiDAR** y levantamientos GNSS-RTK.
	
	2. Seguimiento en tiempo real de inundaciones mediante radar **Sentinel-1** y el sistema **EFAS** de Copernicus, monitorización de la evolución de la lámina de agua en embalses y humedales protegidos (como Doñana o las Tablas de Daimiel), teledetección de clorofila y eutrofización en masas de agua superficiales (Directiva Marco del Agua) y control de extracciones ilegales y superficies de regadío mediante series temporales Sentinel-2.

- **3. Protección del medio marino y gestión integrada del litoral**:

    1. Zonificación espacial de los **Planes de Ordenación del Espacio Marítimo (POEM, Real Decreto 150/2023)** y seguimiento de los **once descriptores del Buen Estado Ambiental** de las **Estrategias Marinas** (Ley 41/2010) mediante datos oceanográficos del **Servicio Marino de Copernicus (CMEMS)**.

    2. **Detección satelital de vertidos de hidrocarburos** y vigilancia de buques mediante constelaciones radar **Sentinel-1** (servicio _CleanSeaNet_ de la Agencia Europea de Seguridad Marítima —EMSA— en apoyo a SASEMAR y al Sistema Nacional de Respuesta ante la contaminación marina), cartografía batimétrica y de praderas de _Posidonia oceanica_, y seguimiento de la **erosión costera y subida del nivel del mar** con datos LiDAR, ortofotos históricas y altimetría Sentinel-6.

- **4. Evaluación ambiental, inspección ambiental, calidad del aire y acción climática**:

    1. Análisis espacial multicriterio en los procedimientos de **Evaluación Ambiental Estratégica (EAE)** y **Evaluación de Impacto Ambiental (EIA)** (Ley 21/2013), incluyendo el cruce georreferenciado de alternativas de proyectos energéticos o infraestructuras con la **Zonificación Ambiental para Energías Renovables** del MITECO.

    2. **Inspección ambiental y persecución de delitos ecológicos** (SEPRONA, Confederaciones Hidrográficas e inspectores autonómicos) mediante series históricas de ortofotos PNOA e imágenes Sentinel para detectar vertederos incontrolados, roturaciones ilegales, ocupaciones del dominio público o extracciones clandestinas de áridos y agua.

    3. **Vigilancia de la calidad del aire y cambio climático** mediante los datos del **Servicio Atmosférico (CAMS)** y **Servicio de Cambio Climático (C3S)** de Copernicus (predicción de intrusiones de polvo sahariano, episodios de ozono troposférico y partículas, inventarios de emisiones de metano con Sentinel-5P, contabilidad de sumideros de carbono LULUCF y escenarios climáticos regionalizados para el PNACC).