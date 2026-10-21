-- Base de datos del sistema
CREATE DATABASE IF NOT EXISTS `db_academica`
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_general_ci;

USE `db_academica`;

-- --------------------------------------------------------
-- Tabla de usuarios
-- --------------------------------------------------------

CREATE TABLE IF NOT EXISTS `usuarios_usss020425` (
  `idUsuario` int(10) NOT NULL AUTO_INCREMENT,
  `usuario` char(35) NOT NULL,
  `clave` char(35) NOT NULL,
  `nombre` char(85) NOT NULL,
  `direccion` char(100) NOT NULL,
  `telefono` char(9) NOT NULL,
  PRIMARY KEY (`idUsuario`),
  UNIQUE KEY `usuario_UNIQUE` (`usuario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Usuario inicial para poder ingresar al sistema
INSERT IGNORE INTO `usuarios_usss020425`
  (`usuario`, `clave`, `nombre`, `direccion`, `telefono`)
VALUES
  ('admin', 'admin123', 'Administrador del Sistema', 'Oficina Central', '7777-7777');

-- --------------------------------------------------------
-- Tablas utilizadas por los módulos existentes
-- --------------------------------------------------------

CREATE TABLE IF NOT EXISTS `clientes` (
  `idCliente` int(10) NOT NULL AUTO_INCREMENT,
  `codigo` char(10) NOT NULL,
  `nombre` char(100) NOT NULL,
  `direccion` char(150) NOT NULL,
  `telefono` char(10) NOT NULL,
  `email` char(150) NOT NULL,
  `tipo` char(10) NOT NULL DEFAULT 'particular',
  PRIMARY KEY (`idCliente`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `clientes` (`codigo`, `nombre`, `direccion`, `telefono`, `email`, `tipo`)
SELECT '001', 'Luis Hernandez', 'Usulutan', '4545-3256', 'luishernandez@ugb.edu.sv', 'particular'
WHERE NOT EXISTS (SELECT 1 FROM `clientes` WHERE `codigo` = '001');

CREATE TABLE IF NOT EXISTS `productos` (
  `idProducto` int(10) NOT NULL AUTO_INCREMENT,
  `codigo` char(10) NOT NULL,
  `descripcion` char(100) NOT NULL,
  `estado` char(10) NOT NULL DEFAULT 'activo',
  PRIMARY KEY (`idProducto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `productos` (`codigo`, `descripcion`, `estado`)
SELECT '001', 'Producto de ejemplo', 'activo'
WHERE NOT EXISTS (SELECT 1 FROM `productos` WHERE `codigo` = '001');
