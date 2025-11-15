<?php
// Datos de ejemplo (mini base de datos)
$data = [
  ["usuario" => "Luis", "producto" => "Laptop"],
  ["usuario" => "Luis", "producto" => "Mouse"],
  ["usuario" => "Ana",  "producto" => "Laptop"],
  ["usuario" => "Ana",  "producto" => "Audifonos"],
  ["usuario" => "Carla","producto" => "Mouse"]
];

function recomendar($user, $data) {
    $productos_usuario = [];

    // Productos del usuario
    foreach ($data as $row) {
        if (strtolower($row["usuario"]) == strtolower($user)) {
            $productos_usuario[] = $row["producto"];
        }
    }

    // Productos recomendados
    $recomendados = [];
    foreach ($data as $row) {
        if (
            strtolower($row["usuario"]) != strtolower($user)
            && !in_array($row["producto"], $productos_usuario)
        ) {
            $recomendados[] = $row["producto"];
        }
    }

    return array_unique($recomendados);
}

// Si se envió el formulario
$usuarioIngresado = $_POST['usuario'] ?? null;
$recs = ($usuarioIngresado) ? recomendar($usuarioIngresado, $data) : [];
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Chatbot Recomendador</title>
    <style>
        body { 
            font-family: Arial; 
            background: #f5f5f5; 
            padding: 20px; 
        }
        .chatbox {
            width: 400px;
            background: white;
            padding: 20px;
            margin: auto;
            border-radius: 10px;
            box-shadow: 0 0 10px #ddd;
        }
        input[type="text"] {
            width: 90%; 
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #aaa;
        }
        input[type="submit"] {
            margin-top: 10px;
            padding: 10px 20px;
            background: #007bff; 
            color: white; 
            border: none; 
            border-radius: 5px;
            cursor: pointer;
        }
        .response {
            margin-top: 20px;
            background: #e8f0fe;
            padding: 15px;
            border-radius: 5px;
        }
    </style>
</head>
<body>

    <div class="chatbox">
        <h2>Chatbot Recomendador</h2>

        <form method="POST">
            <label>Ingresa tu nombre:</label><br>
            <input type="text" name="usuario" placeholder="Ej: Luis, Ana..." required>
            <input type="submit" value="Consultar">
        </form>

        <?php if ($usuarioIngresado): ?>
            <div class="response">
                <p><strong>Usuario:</strong> <?php echo htmlspecialchars($usuarioIngresado); ?></p>

                <?php if (empty($recs)): ?>
                    <p>No tengo recomendaciones para ti.</p>
                <?php else: ?>
                    <p><strong>Productos recomendados:</strong></p>
                    <ul>
                        <?php foreach ($recs as $prod): ?>
                            <li><?php echo $prod; ?></li>
                        <?php endforeach; ?>
                    </ul>
                <?php endif; ?>
            </div>
        <?php endif; ?>
    </div>

</body>
</html>