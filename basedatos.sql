-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         10.4.32-MariaDB - mariadb.org binary distribution
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.20.0.7320
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para registrocalificado_fin
CREATE DATABASE IF NOT EXISTS `registrocalificado_fin` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;
USE `registrocalificado_fin`;

-- Volcando estructura para tabla registrocalificado_fin.asignacion_evaluador
CREATE TABLE IF NOT EXISTS `asignacion_evaluador` (
  `idAsignacion` int(11) NOT NULL AUTO_INCREMENT,
  `idEvaluacionItem_FK` int(11) NOT NULL,
  `idEvaluador_FK` int(11) NOT NULL,
  `es_responsable_principal` tinyint(1) NOT NULL DEFAULT 0,
  PRIMARY KEY (`idAsignacion`),
  UNIQUE KEY `uk_evaluador_item` (`idEvaluacionItem_FK`,`idEvaluador_FK`),
  KEY `FK_asignacion_evaluador` (`idEvaluador_FK`),
  CONSTRAINT `FK_asignacion_evalitem` FOREIGN KEY (`idEvaluacionItem_FK`) REFERENCES `evaluacion_item` (`idEvaluacionItem`),
  CONSTRAINT `FK_asignacion_evaluador` FOREIGN KEY (`idEvaluador_FK`) REFERENCES `usuario` (`idUsuario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.asignacion_evaluador: ~0 rows (aproximadamente)

-- Volcando estructura para tabla registrocalificado_fin.calificacion_detalle
CREATE TABLE IF NOT EXISTS `calificacion_detalle` (
  `idDetalle` int(11) NOT NULL AUTO_INCREMENT,
  `idEvaluacionItem_FK` int(11) NOT NULL,
  `idEvaluador_FK` int(11) NOT NULL,
  `calificacion` decimal(3,2) NOT NULL,
  `observacion` text DEFAULT NULL,
  `fecha_registro` datetime DEFAULT current_timestamp(),
  PRIMARY KEY (`idDetalle`),
  UNIQUE KEY `uk_detalle_evaluador` (`idEvaluacionItem_FK`,`idEvaluador_FK`),
  KEY `calificacion_detalle_ibfk_2` (`idEvaluador_FK`),
  CONSTRAINT `calificacion_detalle_ibfk_1` FOREIGN KEY (`idEvaluacionItem_FK`) REFERENCES `evaluacion_item` (`idEvaluacionItem`),
  CONSTRAINT `calificacion_detalle_ibfk_2` FOREIGN KEY (`idEvaluador_FK`) REFERENCES `usuario` (`idUsuario`),
  CONSTRAINT `chk_nota_rango` CHECK (`calificacion` >= 0.0 and `calificacion` <= 5.0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.calificacion_detalle: ~0 rows (aproximadamente)

-- Volcando estructura para tabla registrocalificado_fin.cargo
CREATE TABLE IF NOT EXISTS `cargo` (
  `idCargo` int(11) NOT NULL AUTO_INCREMENT,
  `nombreCargo` varchar(120) NOT NULL,
  PRIMARY KEY (`idCargo`),
  UNIQUE KEY `nombreCargo` (`nombreCargo`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.cargo: ~5 rows (aproximadamente)
INSERT IGNORE INTO `cargo` (`idCargo`, `nombreCargo`) VALUES
	(1, 'APRENDIZ'),
	(2, 'INSTRUCTOR'),
	(3, 'COORDINADOR ACADEMICO'),
	(4, 'SUBDIRECTOR'),
	(5, 'EGRESADO');

-- Volcando estructura para tabla registrocalificado_fin.centroformacion
CREATE TABLE IF NOT EXISTS `centroformacion` (
  `idCentro` int(11) NOT NULL AUTO_INCREMENT,
  `nombreCentro` varchar(150) NOT NULL,
  `direccion` varchar(200) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `idRegional_FK` int(11) NOT NULL,
  `idMunicipio_FK` int(11) NOT NULL,
  PRIMARY KEY (`idCentro`),
  KEY `FK_centroformacion_municipio` (`idMunicipio_FK`),
  KEY `FK_centroformacion_regional` (`idRegional_FK`),
  CONSTRAINT `FK_centroformacion_municipio` FOREIGN KEY (`idMunicipio_FK`) REFERENCES `municipio` (`idMunicipio`),
  CONSTRAINT `FK_centroformacion_regional` FOREIGN KEY (`idRegional_FK`) REFERENCES `regional` (`idRegional`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.centroformacion: ~5 rows (aproximadamente)
INSERT IGNORE INTO `centroformacion` (`idCentro`, `nombreCentro`, `direccion`, `telefono`, `idRegional_FK`, `idMunicipio_FK`) VALUES
	(1, 'Centro Agropecuario', 'Vereda La Rejoya', '6028209801', 1, 1),
	(2, 'Centro de Teleinformática y Producción Industrial', 'Calle 5 # 3-45', '6028209800', 1, 1),
	(3, 'Centro de Comercio y Servicios', 'Carrera 9 # 12-34', '6028209802', 1, 1),
	(4, 'Centro de Electricidad y Automatización Industrial', 'Calle 15 # 10-20', '6025555555', 2, 2),
	(5, 'Centro Minero', 'Km 4 Vía Sogamoso', '6087700000', 3, 3);

-- Volcando estructura para tabla registrocalificado_fin.condicion
CREATE TABLE IF NOT EXISTS `condicion` (
  `idCondicion` int(11) NOT NULL AUTO_INCREMENT,
  `nombreCondicion` varchar(150) DEFAULT NULL,
  PRIMARY KEY (`idCondicion`),
  UNIQUE KEY `nombreCondicion` (`nombreCondicion`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.condicion: ~9 rows (aproximadamente)
INSERT IGNORE INTO `condicion` (`idCondicion`, `nombreCondicion`) VALUES
	(1, 'Denominación'),
	(2, 'Justificación'),
	(3, 'Aspectos Curriculares'),
	(4, 'Organización de Actividades Académicas y Proceso Formativo'),
	(5, 'Investigación, Innovación y/o Creación Artística y Cultural'),
	(6, 'Relación con el Sector Externo'),
	(7, 'Profesores'),
	(8, 'Medios Educativos'),
	(9, 'Infraestructura Física y Tecnológica');

-- Volcando estructura para tabla registrocalificado_fin.direcciongeneral
CREATE TABLE IF NOT EXISTS `direcciongeneral` (
  `idDirecciongeneral` int(11) NOT NULL AUTO_INCREMENT,
  `nombrePrincipal` varchar(200) DEFAULT NULL,
  PRIMARY KEY (`idDirecciongeneral`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.direcciongeneral: ~1 rows (aproximadamente)
INSERT IGNORE INTO `direcciongeneral` (`idDirecciongeneral`, `nombrePrincipal`) VALUES
	(1, 'Dirección General SENA');

-- Volcando estructura para tabla registrocalificado_fin.evaluacion
CREATE TABLE IF NOT EXISTS `evaluacion` (
  `idEvaluacion` int(11) NOT NULL AUTO_INCREMENT,
  `estadoEvaluacion` enum('En Proceso','Finalizada','Cancelada') NOT NULL,
  `fecha_creacion` date NOT NULL,
  `idPrograma_FK` int(11) NOT NULL,
  `idCentro_FK` int(11) NOT NULL,
  PRIMARY KEY (`idEvaluacion`),
  KEY `FK_evaluacion_centroformacion` (`idCentro_FK`),
  KEY `FK_evaluacion_programaformacion` (`idPrograma_FK`),
  CONSTRAINT `FK_evaluacion_centroformacion` FOREIGN KEY (`idCentro_FK`) REFERENCES `centroformacion` (`idCentro`),
  CONSTRAINT `FK_evaluacion_programaformacion` FOREIGN KEY (`idPrograma_FK`) REFERENCES `programaformacion` (`idPrograma`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.evaluacion: ~2 rows (aproximadamente)
INSERT IGNORE INTO `evaluacion` (`idEvaluacion`, `estadoEvaluacion`, `fecha_creacion`, `idPrograma_FK`, `idCentro_FK`) VALUES
	(1, 'En Proceso', '2026-12-03', 1, 1),
	(2, 'En Proceso', '2026-12-03', 1, 1);

-- Volcando estructura para tabla registrocalificado_fin.evaluacion_item
CREATE TABLE IF NOT EXISTS `evaluacion_item` (
  `idEvaluacionItem` int(11) NOT NULL AUTO_INCREMENT,
  `idEvaluacion_FK` int(11) NOT NULL,
  `idItem_FK` int(11) NOT NULL,
  `calificacion_promedio` decimal(3,2) DEFAULT NULL,
  `cantidad_evaluadores` int(11) NOT NULL DEFAULT 0,
  `fecha_calculo` datetime DEFAULT current_timestamp(),
  PRIMARY KEY (`idEvaluacionItem`),
  KEY `evaluacion_item_ibfk_1` (`idEvaluacion_FK`),
  KEY `evaluacion_item_ibfk_2` (`idItem_FK`),
  CONSTRAINT `evaluacion_item_ibfk_1` FOREIGN KEY (`idEvaluacion_FK`) REFERENCES `evaluacion` (`idEvaluacion`),
  CONSTRAINT `evaluacion_item_ibfk_2` FOREIGN KEY (`idItem_FK`) REFERENCES `items` (`idItem`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.evaluacion_item: ~0 rows (aproximadamente)

-- Volcando estructura para tabla registrocalificado_fin.items
CREATE TABLE IF NOT EXISTS `items` (
  `idItem` int(11) NOT NULL AUTO_INCREMENT,
  `nombre_item` varchar(250) DEFAULT NULL,
  `idCondicion_FK` int(11) DEFAULT NULL,
  PRIMARY KEY (`idItem`),
  KEY `FK_items_condicion` (`idCondicion_FK`),
  CONSTRAINT `FK_items_condicion` FOREIGN KEY (`idCondicion_FK`) REFERENCES `condicion` (`idCondicion`)
) ENGINE=InnoDB AUTO_INCREMENT=42 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.items: ~41 rows (aproximadamente)
INSERT IGNORE INTO `items` (`idItem`, `nombre_item`, `idCondicion_FK`) VALUES
	(1, 'Documento de análisis de la denominación...', 1),
	(2, 'Documento de análisis de la empleabilidad...', 2),
	(3, 'Documento de análisis de la matriz de pertinencia...', 2),
	(4, 'Evidencia de participación en eventos...', 3),
	(5, 'Soportes de vínculo con el sector productivo...', 3),
	(6, 'Evidencia de conceptualización teórica...', 3),
	(7, 'Seguimiento a etapa productiva...', 3),
	(8, 'Lista de verificación de ejecución...', 3),
	(9, 'Reporte de Juicios Evaluativos...', 3),
	(10, 'Actas de equipo ejecutor...', 3),
	(11, 'Acta de cierre de formación...', 3),
	(12, 'Actas de Comité de Evaluación...', 3),
	(13, 'Planes de mejoramiento...', 3),
	(14, 'Correlación horas programa...', 4),
	(15, 'Planeación pedagógica...', 4),
	(16, 'Organización de actividades en LMS...', 4),
	(17, 'Soporte de competencia de investigación...', 5),
	(18, 'Soporte de capacitación en investigación...', 5),
	(19, 'Soporte de grupo de investigación...', 5),
	(20, 'Reporte de horas de investigación...', 5),
	(21, 'Reporte de proyectos de investigación...', 5),
	(22, 'Acuerdos y convenios con sector externo...', 6),
	(23, 'Proyectos de emprendimiento...', 6),
	(24, 'Proyectos articulados...', 6),
	(25, 'Vínculo con sector productivo en etapa productiva...', 6),
	(26, 'Plantilla de instructores...', 7),
	(27, 'Plan de contratación...', 7),
	(28, 'Reporte de contratos...', 7),
	(29, 'Evidencias de talento humano...', 7),
	(30, 'Informe de capacitaciones...', 7),
	(31, 'Resultados de evaluación de desempeño...', 7),
	(32, 'Validación de medios educativos...', 8),
	(33, 'Plan de mantenimiento de medios...', 8),
	(34, 'Informe de biblioteca...', 8),
	(35, 'Fichas técnicas de ambientes...', 9),
	(36, 'Plantilla de infraestructura...', 9),
	(37, 'Descripción de infraestructura tecnológica...', 9),
	(38, 'Evidencia adicional de infraestructura...', 9),
	(39, 'Documento extra de medios educativos...', 8),
	(40, 'Documento extra de instructores...', 7),
	(41, 'Documento extra de denominación...', 1);

-- Volcando estructura para tabla registrocalificado_fin.municipio
CREATE TABLE IF NOT EXISTS `municipio` (
  `idMunicipio` int(11) NOT NULL AUTO_INCREMENT,
  `nombreMunicipio` varchar(100) NOT NULL,
  `idRegional_FK` int(11) DEFAULT NULL,
  PRIMARY KEY (`idMunicipio`),
  KEY `FK_municipio_regional` (`idRegional_FK`),
  CONSTRAINT `FK_municipio_regional` FOREIGN KEY (`idRegional_FK`) REFERENCES `regional` (`idRegional`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.municipio: ~3 rows (aproximadamente)
INSERT IGNORE INTO `municipio` (`idMunicipio`, `nombreMunicipio`, `idRegional_FK`) VALUES
	(1, 'Popayán', 1),
	(2, 'Cali', 2),
	(3, 'Sogamoso', 3);

-- Volcando estructura para tabla registrocalificado_fin.programaformacion
CREATE TABLE IF NOT EXISTS `programaformacion` (
  `idPrograma` int(11) NOT NULL AUTO_INCREMENT,
  `nombrePrograma` varchar(200) NOT NULL,
  `version` varchar(50) NOT NULL DEFAULT 'V1',
  `modalidad` enum('Presencial','Virtual','A Distancia') NOT NULL DEFAULT 'Presencial',
  `oferta` varchar(100) DEFAULT 'Regular',
  `nivel` varchar(50) NOT NULL,
  `duracion` int(11) NOT NULL,
  PRIMARY KEY (`idPrograma`),
  UNIQUE KEY `nombrePrograma` (`nombrePrograma`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.programaformacion: ~3 rows (aproximadamente)
INSERT IGNORE INTO `programaformacion` (`idPrograma`, `nombrePrograma`, `version`, `modalidad`, `oferta`, `nivel`, `duracion`) VALUES
	(1, 'Análisis y Desarrollo de Software', 'V1', 'Presencial', 'Regular', 'Tecnólogo', 27),
	(2, 'Gestión de Redes de Datos', 'V1', 'Virtual', 'Regular', 'Tecnólogo', 24),
	(3, 'Gestión Empresarial', 'V1', 'A Distancia', 'Especial', 'Tecnólogo', 24);

-- Volcando estructura para tabla registrocalificado_fin.regional
CREATE TABLE IF NOT EXISTS `regional` (
  `idRegional` int(11) NOT NULL AUTO_INCREMENT,
  `nombreRegional` varchar(100) NOT NULL,
  `idDirecciongeneral_FK` int(11) DEFAULT NULL,
  PRIMARY KEY (`idRegional`),
  KEY `FK_regional_direcciongeneral` (`idDirecciongeneral_FK`),
  CONSTRAINT `FK_regional_direcciongeneral` FOREIGN KEY (`idDirecciongeneral_FK`) REFERENCES `direcciongeneral` (`idDirecciongeneral`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.regional: ~3 rows (aproximadamente)
INSERT IGNORE INTO `regional` (`idRegional`, `nombreRegional`, `idDirecciongeneral_FK`) VALUES
	(1, 'Regional Cauca', 1),
	(2, 'Regional Valle', 1),
	(3, 'Regional Boyacá', 1);

-- Volcando estructura para tabla registrocalificado_fin.registrocalificado
CREATE TABLE IF NOT EXISTS `registrocalificado` (
  `idRegistro` int(11) NOT NULL AUTO_INCREMENT,
  `fechaExpedicion` date DEFAULT NULL,
  `fechaVencimiento` date DEFAULT NULL,
  `añosVigencia` int(11) DEFAULT 7,
  `estado` enum('Vigente','Proximo a Vencer','En Renovación','Vencido') DEFAULT 'Vigente',
  `idPrograma` int(11) NOT NULL,
  PRIMARY KEY (`idRegistro`),
  UNIQUE KEY `idPrograma` (`idPrograma`),
  CONSTRAINT `registrocalificado_ibfk_1` FOREIGN KEY (`idPrograma`) REFERENCES `programaformacion` (`idPrograma`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.registrocalificado: ~1 rows (aproximadamente)
INSERT IGNORE INTO `registrocalificado` (`idRegistro`, `fechaExpedicion`, `fechaVencimiento`, `añosVigencia`, `estado`, `idPrograma`) VALUES
	(1, '2026-02-02', '2033-02-02', 7, 'Vigente', 1),
	(2, '2026-05-01', '2033-05-01', 7, 'Vigente', 2);

-- Volcando estructura para tabla registrocalificado_fin.rol
CREATE TABLE IF NOT EXISTS `rol` (
  `idRol` int(11) NOT NULL AUTO_INCREMENT,
  `nombreRol` varchar(100) NOT NULL,
  `tipo` enum('Global','Especifico') NOT NULL DEFAULT 'Global',
  PRIMARY KEY (`idRol`),
  UNIQUE KEY `nombreRol` (`nombreRol`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.rol: ~19 rows (aproximadamente)
INSERT IGNORE INTO `rol` (`idRol`, `nombreRol`, `tipo`) VALUES
	(1, 'Subdirector de Centro', 'Global'),
	(2, 'Líder de Bienestar al Aprendiz', 'Global'),
	(3, 'Coordinador de Formación', 'Global'),
	(4, 'Coordinador de Administración Educativa', 'Global'),
	(5, 'Profesional de Diseño Curricular', 'Global'),
	(6, 'Recursos Tecnológicos', 'Global'),
	(7, 'Aseguramiento de Calidad', 'Global'),
	(8, 'Evaluador', 'Global'),
	(9, 'Coordinador Académico del área', 'Especifico'),
	(10, 'Instructor', 'Especifico'),
	(11, 'Instructor SENNOVA', 'Especifico'),
	(12, 'Aprendiz', 'Especifico'),
	(13, 'Egresado', 'Especifico'),
	(14, 'EPC', 'Especifico'),
	(15, 'ENI', 'Especifico'),
	(16, 'SIGA', 'Especifico'),
	(17, 'Dinamizador SENNOVA', 'Especifico'),
	(18, 'Dinamizador Planeación', 'Especifico'),
	(19, 'Etapa Productiva', 'Especifico');

-- Volcando estructura para tabla registrocalificado_fin.usuario
CREATE TABLE IF NOT EXISTS `usuario` (
  `idUsuario` int(11) NOT NULL AUTO_INCREMENT,
  `nombres` varbinary(450) DEFAULT NULL,
  `apellidos` varbinary(450) DEFAULT NULL,
  `correoInstitucional` varbinary(450) DEFAULT NULL,
  `contrasena` varbinary(450) DEFAULT NULL,
  `fechaRegistro` datetime DEFAULT current_timestamp(),
  `idRol` int(11) DEFAULT NULL,
  `idCargo` int(11) DEFAULT NULL,
  `idCentroF_fk` int(11) DEFAULT NULL,
  `estado` enum('Activo','Inactivo') DEFAULT 'Activo',
  PRIMARY KEY (`idUsuario`),
  UNIQUE KEY `correoInstitucional` (`correoInstitucional`) USING BTREE,
  KEY `FK_usuario_centroformacion` (`idCentroF_fk`),
  KEY `usuario_ibfk_1` (`idRol`),
  KEY `usuario_ibfk_2` (`idCargo`),
  CONSTRAINT `FK_usuario_centroformacion` FOREIGN KEY (`idCentroF_fk`) REFERENCES `centroformacion` (`idCentro`),
  CONSTRAINT `usuario_ibfk_1` FOREIGN KEY (`idRol`) REFERENCES `rol` (`idRol`),
  CONSTRAINT `usuario_ibfk_2` FOREIGN KEY (`idCargo`) REFERENCES `cargo` (`idCargo`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla registrocalificado_fin.usuario: ~3 rows (aproximadamente)
INSERT IGNORE INTO `usuario` (`idUsuario`, `nombres`, `apellidos`, `correoInstitucional`, `contrasena`, `fechaRegistro`, `idRol`, `idCargo`, `idCentroF_fk`, `estado`) VALUES
	(1, _binary 0x03f6c28e38dd2ede1b134b0877a31363, _binary 0x03f6c28e38dd2ede1b134b0877a31363, _binary 0x3c2a7e2ce67a68452b570e542856b432, _binary 0x4c33b3c956bdfd2fd5dd5f95db6798de, '2026-12-03 16:14:36', 7, NULL, 1, 'Activo'),
	(2, _binary 0xf2c79d5887723bd4cddae900319dfe29, _binary 0xf2c79d5887723bd4cddae900319dfe29, _binary 0x920c34f6cdb4b738968f211cb48d0537f5d68a58bbb11497024a92d6f125c234, _binary 0x4c33b3c956bdfd2fd5dd5f95db6798de, '2026-12-03 16:27:19', 7, NULL, 1, 'Activo'),
	(3, _binary 0x9a7b05c6e33d79ad4a0cca426acbc815, _binary 0x9a7b05c6e33d79ad4a0cca426acbc815, _binary 0xad26eafbe8fa22199aa56df362fbc32c, _binary 0x4c33b3c956bdfd2fd5dd5f95db6798de, '2026-12-03 16:45:35', 7, NULL, 4, 'Activo');

-- Volcando estructura para función registrocalificado_fin.decrypt_data
DELIMITER //
CREATE FUNCTION `decrypt_data`(dato_encriptado VARBINARY(500)) RETURNS varchar(500) CHARSET utf8mb4 COLLATE utf8mb4_general_ci
    DETERMINISTIC
BEGIN
    IF dato_encriptado IS NULL THEN RETURN NULL; END IF;
    RETURN CAST(AES_DECRYPT(dato_encriptado, 'S3NA_Cl4v3_S3cr3t4_2026') AS CHAR);
END//
DELIMITER ;

-- Volcando estructura para función registrocalificado_fin.encrypt_data
DELIMITER //
CREATE FUNCTION `encrypt_data`(dato VARCHAR(500)) RETURNS varbinary(500)
    DETERMINISTIC
BEGIN
    IF dato IS NULL OR dato = '' THEN RETURN NULL; END IF;
    RETURN AES_ENCRYPT(dato, 'S3NA_Cl4v3_S3cr3t4_2026');
END//
DELIMITER ;

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
