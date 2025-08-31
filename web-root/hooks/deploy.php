<?php
/**
 * Webhook de Despliegue Automático para Kuchiuyas
 * Endpoint seguro para GitHub que ejecuta git pull automáticamente
 * 
 * Configuración:
 * 1. Subir este archivo a public_html/hooks/deploy.php
 * 2. Configurar webhook en GitHub con URL: https://tu-dominio.com/hooks/deploy.php
 * 3. Usar el mismo SECRET en GitHub y en este archivo
 */

// Configuración del webhook
$config = [
    'secret' => 'TU_SECRET_SUPER_SEGURO_AQUI', // Cambiar por un secret fuerte
    'repo_path' => '/home/USUARIO/domains/tu-dominio.com/public_html/wp-content/themes/kuchiuyas-theme', // Ruta al tema
    'branch' => 'main', // Branch a desplegar
    'log_file' => '/tmp/kuchiuyas-webhook.log', // Archivo de log
    'max_execution_time' => 300, // 5 minutos máximo
    'allowed_ips' => [] // IPs permitidas (vacío = todas)
];

// Función de logging
function logMessage($message) {
    global $config;
    $timestamp = date('Y-m-d H:i:s');
    $logEntry = "[$timestamp] $message" . PHP_EOL;
    file_put_contents($config['log_file'], $logEntry, FILE_APPEND | LOCK_EX);
}

// Función para verificar IP (opcional)
function isAllowedIP() {
    global $config;
    if (empty($config['allowed_ips'])) return true;
    
    $clientIP = $_SERVER['REMOTE_ADDR'] ?? $_SERVER['HTTP_X_FORWARDED_FOR'] ?? 'unknown';
    return in_array($clientIP, $config['allowed_ips']);
}

// Función para verificar signature de GitHub
function verifySignature($payload, $signature, $secret) {
    if (empty($signature)) return false;
    
    $expectedSignature = 'sha256=' . hash_hmac('sha256', $payload, $secret);
    return hash_equals($expectedSignature, $signature);
}

// Función para ejecutar comando git
function executeGitCommand($command, $cwd) {
    $descriptors = [
        0 => ['pipe', 'r'],
        1 => ['pipe', 'w'],
        2 => ['pipe', 'w']
    ];
    
    $process = proc_open($command, $descriptors, $pipes, $cwd);
    
    if (!is_resource($process)) {
        throw new Exception("No se pudo ejecutar el comando: $command");
    }
    
    $output = stream_get_contents($pipes[1]);
    $error = stream_get_contents($pipes[2]);
    
    fclose($pipes[0]);
    fclose($pipes[1]);
    fclose($pipes[2]);
    
    $returnCode = proc_close($process);
    
    return [
        'return_code' => $returnCode,
        'output' => $output,
        'error' => $error
    ];
}

// Iniciar logging
logMessage("Webhook iniciado - IP: " . ($_SERVER['REMOTE_ADDR'] ?? 'unknown'));

// Verificar método HTTP
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    logMessage("Método HTTP no permitido: " . $_SERVER['REQUEST_METHOD']);
    exit('Método no permitido');
}

// Verificar IP si está configurado
if (!isAllowedIP()) {
    http_response_code(403);
    logMessage("IP no permitida: " . ($_SERVER['REMOTE_ADDR'] ?? 'unknown'));
    exit('IP no permitida');
}

// Obtener payload y signature
$payload = file_get_contents('php://input');
$signature = $_SERVER['HTTP_X_HUB_SIGNATURE_256'] ?? '';

// Verificar signature
if (!verifySignature($payload, $signature, $config['secret'])) {
    http_response_code(401);
    logMessage("Signature inválida");
    exit('Signature inválida');
}

// Parsear payload JSON
$data = json_decode($payload, true);
if (!$data) {
    http_response_code(400);
    logMessage("Payload JSON inválido");
    exit('Payload inválido');
}

// Verificar que es un push al branch correcto
$ref = $data['ref'] ?? '';
$branch = basename($ref);
$repository = $data['repository']['full_name'] ?? '';

logMessage("Evento recibido - Repo: $repository, Branch: $branch, Ref: $ref");

if ($branch !== $config['branch']) {
    logMessage("Branch no coincide: $branch != " . $config['branch']);
    exit('Branch no coincide');
}

// Verificar que el directorio del repo existe
if (!is_dir($config['repo_path'])) {
    http_response_code(500);
    logMessage("Directorio del repo no existe: " . $config['repo_path']);
    exit('Directorio del repo no existe');
}

// Configurar tiempo máximo de ejecución
set_time_limit($config['max_execution_time']);

try {
    logMessage("Iniciando despliegue...");
    
    // Respaldar antes del despliegue
    $backupDir = dirname($config['repo_path']) . '/kuchiuyas-backup-' . date('Y-m-d-H-i-s');
    if (!is_dir($backupDir)) {
        mkdir($backupDir, 0755, true);
    }
    
    $backupResult = executeGitCommand("cp -r . $backupDir", $config['repo_path']);
    if ($backupResult['return_code'] === 0) {
        logMessage("Respaldo creado en: $backupDir");
    }
    
    // Ejecutar git pull
    logMessage("Ejecutando git pull...");
    $gitResult = executeGitCommand("git pull origin " . $config['branch'], $config['repo_path']);
    
    if ($gitResult['return_code'] === 0) {
        logMessage("Git pull exitoso");
        logMessage("Output: " . $gitResult['output']);
        
        // Actualizar submódulos si existen
        if (file_exists($config['repo_path'] . '/.gitmodules')) {
            logMessage("Actualizando submódulos...");
            $submoduleResult = executeGitCommand("git submodule update --init --recursive", $config['repo_path']);
            if ($submoduleResult['return_code'] === 0) {
                logMessage("Submódulos actualizados");
            } else {
                logMessage("Error actualizando submódulos: " . $submoduleResult['error']);
            }
        }
        
        // Aplicar permisos correctos
        logMessage("Aplicando permisos...");
        $chmodResult = executeGitCommand("find . -type d -exec chmod 755 {} \\; && find . -type f -exec chmod 644 {} \\;", $config['repo_path']);
        
        logMessage("Despliegue completado exitosamente");
        http_response_code(200);
        echo json_encode(['status' => 'success', 'message' => 'Despliegue completado']);
        
    } else {
        throw new Exception("Git pull falló: " . $gitResult['error']);
    }
    
} catch (Exception $e) {
    logMessage("Error durante el despliegue: " . $e->getMessage());
    http_response_code(500);
    echo json_encode(['status' => 'error', 'message' => $e->getMessage()]);
}

logMessage("Webhook finalizado");
?>

