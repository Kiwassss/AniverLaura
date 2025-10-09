import os

# Lista de nomes fornecida pelo usuário
nomes = [
    "Aline Vieira",
    "Eloah Trindade",
    "Raíssa Sippert",
    "Valentina Roncato",
    "Kevin Schweig",
    "Emily Venites",
    "Jucimara Sartor",
    "Isadora Kuckner",
    "Manuela Massaia",
    "Carlos Utzig",
    "Davi Hartmann",
    "Caio Simon",
    "Daniela Schardong & acompanhante",
    "Bianca Mohr",
    "Luisa Endres",
    "Maria Hirt",
    "Arthur Franken",
    "Valentina De Cuadra",
    "Bárbara Pilz",
    "Kauê & família Andrades",
    "Amanda Muller",
    "Cassiano Henrique",
    "Wenddel Gabriel",
    "Maria Eduarda",
    "Pedro Butzke",
    "Jordany_Becker",
]

# HTML base para index.html
html_index = """<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Convite Laura</title>
    <link href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&display=swap" rel="stylesheet">
    <style>
        .img-fundo {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            object-fit: cover;
            z-index: 0;
            pointer-events: none;
        }}
        .imagem-meio {{
            display: block;
            margin: 0 auto;
            position: relative;
            top: 49%;
            transform: translateY(-50%);
            width: 100vw;
            max-width: 100vw;
            height: auto;
            z-index: 5;
        }}
        .borda-topo {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 10;
        }}
        .borda-baixo {{
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 5;
        }}
        html, body {{
            margin: 0;
            padding: 0;
            height: 100vh;
            width: 100vw;
            overflow: hidden;
            background: #fff
        }}

.img-full {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: auto;
    max-height: 100vh;
}}

        .mensagem-box {{
            position: absolute;
            left: 50%;
            top: 48%; /* ajuste para alinhar verticalmente ao quadrado */
            transform: translate(-50%, -50%);
            width: 200px !important; /* ajuste para a largura do quadrado vermelho */
            height: 400px !important;  /* ajuste para a altura do quadrado vermelho */
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 300 !important;
            text-align: center;
            overflow: hidden;
            background: none;
        }}
.mensagem-box span {{
    font-family: 'Luckiest Guy', cursive, Arial, sans-serif;
    color: #ffe97b;
    font-size: 1.3em !important;
    word-break: break-word;
    line-height: 1.1;
    text-shadow: 2px 2px 8px #00000060;
    max-width: 100%;
    max-height: 100%;
    display: block;
}}
        @media (max-width: 700px) {{
            .mensagem-box {{
                width: 90vw;
                height: 70px;
            }}
            .mensagem-box span {{
                font-size: 1em;
            }}
        }}
    </style>
</head>
<body>
    <img src="../imagem/fundo.png" alt="Fundo" class="img-fundo">
    <img src="../imagem/meio1.png" alt="Imagem do meio" class="imagem-meio">
    <img src="../imagem/bordacima.png" alt="Borda superior" class="borda-topo">
    <img src="../imagem/bordabaixo.png" alt="Borda inferior" class="borda-baixo">
    <!-- Imagem principal removida para adicionar imagens individualmente -->
    <div class="mensagem-box" style="display: flex; flex-direction: column; align-items: center;">
        <span id="mensagem"></span>
        <div class="confirm-buttons" style="margin-top: 20px; display: flex; justify-content: center; gap: 20px;">
            <button style="padding: 10px 20px; border: 2px solid #fff; border-radius: 12px; background: transparent; color: #fff; font-family: 'Luckiest Guy', cursive; font-size: 1.2em; cursor: pointer;">SIM</button>
            <button style="padding: 10px 20px; border: 2px solid #fff; border-radius: 12px; background: transparent; color: #fff; font-family: 'Luckiest Guy', cursive; font-size: 1.2em; cursor: pointer;">NÃO</button>
        </div>
    </div>
    <script>
        // ENDPOINT: URL do serviço no Render
        const RENDER_URL = 'https://aniverlaura.onrender.com'; // URL do backend

        let nome = "{nome}";
        const mensagemElement = document.getElementById('mensagem');
        mensagemElement.textContent = `${{nome}}, Siga o coelho branco e venha viver meus 15 anos no País das Maravilhas! Confirme sua presença até 15 de novembro para fazer parte dessa aventura inesquecível!`;

        // Função para buscar escolha salva no backend
        async function fetchChoice() {{
            if (!RENDER_URL || RENDER_URL.includes('SEU_SERVICO')) return null;
            try {{
                const response = await fetch(`${{RENDER_URL}}/choice?nome=${{encodeURIComponent(nome)}}`);
                const data = await response.json();
                return data.escolha;
            }} catch (e) {{
                console.warn('Erro ao buscar escolha:', e);
                return null;
            }}
        }}

        // Função para salvar escolha no backend
        async function saveChoice(escolha) {{
            if (!RENDER_URL || RENDER_URL.includes('SEU_SERVICO')) return {{ok: false, error: 'no-backend'}};
            try {{
                const response = await fetch(`${{RENDER_URL}}/save`, {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/json'}},
                    body: JSON.stringify({{ nome: nome, escolha: escolha }})
                }});
                return await response.json();
            }} catch (e) {{
                console.warn('Erro ao salvar escolha:', e);
                return {{ok: false, error: e.message}};
            }}
        }}

        // Verificar se já respondeu e redirecionar
        (async () => {{
            const savedChoice = await fetchChoice();
            if (savedChoice) {{
                if (savedChoice === 'sim') {{
                    window.location.href = 'Sim.html?nome=' + encodeURIComponent(nome);
                }} else if (savedChoice === 'nao') {{
                    window.location.href = 'Nao.html?nome=' + encodeURIComponent(nome);
                }}
            }}
        }})();

        // Prevent right-click context menu
        document.addEventListener('contextmenu', function(e) {{
            e.preventDefault();
        }});

        // Prevent drag start
        document.addEventListener('dragstart', function(e) {{
            e.preventDefault();
        }});

        // Prevent text selection
        document.addEventListener('selectstart', function(e) {{
            e.preventDefault();
        }});

        // Button click handlers
        const buttons = document.querySelectorAll('.confirm-buttons button');
        buttons.forEach(button => {{
            button.addEventListener('click', async () => {{
                const isSim = button.textContent === 'SIM';
                const escolha = isSim ? 'sim' : 'nao';

                // Salvar no backend (não bloqueia)
                saveChoice(escolha).then(res => console.debug('Save result:', res)).catch(e => console.warn('Save failed:', e));

                // Mensagem e redirect
                if (isSim) {{
                    mensagemElement.textContent = "Que alegria! Prepare-se, pois juntos vamos viver momentos mágicos no País das Maravilhas!";
                    window.location.href = 'Sim.html?nome=' + encodeURIComponent(nome);
                }} else {{
                    mensagemElement.textContent = "Que pena! O País das Maravilhas sentirá sua falta nessa aventura inesquecível. Esperamos te ver em outra ocasião!";
                    window.location.href = 'Nao.html?nome=' + encodeURIComponent(nome);
                }}
            }});
        }});
    </script>
</body>
</html>
"""

# HTML base para Sim.html
html_sim = """<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Confirmação - Sim</title>
    <link href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&display=swap" rel="stylesheet">
    <style>
        .img-fundo {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            object-fit: cover;
            z-index: 0;
            pointer-events: none;
        }}
        .imagem-meio {{
            display: block;
            margin: 0 auto;
            position: relative;
            top: 49%;
            transform: translateY(-50%);
            width: 100vw;
            max-width: 100vw;
            height: auto;
            z-index: 5;
        }}
        .borda-topo {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 10;
        }}
        .borda-baixo {{
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 5;
        }}
        html, body {{
            margin: 0;
            padding: 0;
            height: 100vh;
            width: 100vw;
            overflow: hidden;
            background: #fff
        }}
        
    .img-full {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: auto;
        max-height: 100vh;
    }}

        .mensagem-box {{
            position: absolute;
            left: 50%;
            top: 48%; /* ajuste para alinhar verticalmente ao quadrado */
            transform: translate(-50%, -50%);
            width: 200px !important; /* ajuste para a largura do quadrado vermelho */
            height: 400px !important;  /* ajuste para a altura do quadrado vermelho */
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 300 !important;    
            text-align: center;
            overflow: hidden;
            background: none;
        }}
    .mensagem-box span {{
        font-family: 'Luckiest Guy', cursive, Arial, sans-serif;
        color: #ffe97b;
        font-size: 1.5em !important;
        word-break: break-word;
        line-height: 1.1;
        text-shadow: 2px 2px 8px #00000060;
        max-width: 100%;
        max-height: 100%;
        display: block;
    }}
        @media (max-width: 700px) {{
            .mensagem-box {{
                width: 90vw;
                height: 70px;
            }}
            .mensagem-box span {{
                font-size: 1em;
            }}
        }}
    </style>
</head>
<body>
    <img src="../imagem/fundo.png" alt="Fundo" class="img-fundo">
    <img src="../imagem/meio1.png" alt="Imagem do meio" class="imagem-meio">
    <img src="../imagem/bordacima.png" alt="Borda superior" class="borda-topo">
    <img src="../imagem/bordabaixo.png" alt="Borda inferior" class="borda-baixo">
    <div class="mensagem-box" style="display: flex; flex-direction: column; align-items: center;">
        <span id="mensagem">Que alegria! Prepare-se, pois juntos vamos viver momentos mágicos no País das Maravilhas!</span>
        <a href="#" onclick="resetChoice()" style="margin-top: 10px; color: #ffe97b; font-size: 0.8em;">Mudou de ideia? Clique aqui!</a>
    </div>
    <script>
        const RENDER_URL = 'https://aniverlaura.onrender.com';
        let urlParams = new URLSearchParams(window.location.search);
        let nome = urlParams.get('nome') || "{nome}";
        async function resetChoice() {{
            if (confirm('Você realmente quer apagar sua escolha?')) {{
                // Reset in backend
                if (RENDER_URL) {{
                    try {{
                        await fetch(`${{RENDER_URL}}/reset`, {{
                            method: 'POST',
                            headers: {{'Content-Type': 'application/json'}},
                            body: JSON.stringify({{ nome }})
                        }});
                    }} catch (e) {{
                        console.warn('Erro ao resetar no backend:', e);
                    }}
                }}
                // Reset in localStorage
                let choices = JSON.parse(localStorage.getItem('choices')) || {{}};
                if (choices[nome]) {{
                    choices[nome].resets = (choices[nome].resets || 0) + 1;
                    choices[nome].choice = null;
                    localStorage.setItem('choices', JSON.stringify(choices));
                }}
                window.location.href = 'index.html';
            }}
        }}
    </script>
</body>
</html>
"""

# HTML base para Nao.html
html_nao = """<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Confirmação - Não</title>
    <link href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&display=swap" rel="stylesheet">
    <style>
        .img-fundo {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            object-fit: cover;
            z-index: 0;
            pointer-events: none;
        }}
        .imagem-meio {{
            display: block;
            margin: 0 auto;
            position: relative;
            top: 49%;
            transform: translateY(-50%);
            width: 100vw;
            max-width: 100vw;
            height: auto;
            z-index: 5;
        }}
        .borda-topo {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 10;
        }}
        .borda-baixo {{
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100vw;
            height: auto;
            z-index: 5;
        }}
        html, body {{
            margin: 0;C
            padding: 0;
            height: 100vh;
            width: 100vw;
            overflow: hidden;
            background: #fff
        }}
        
    .img-full {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: auto;
        max-height: 100vh;
    }}

        .mensagem-box {{
            position: absolute;
            left: 50%;
            top: 48%; /* ajuste para alinhar verticalmente ao quadrado */
            transform: translate(-50%, -50%);
            width: 200px !important; /* ajuste para a largura do quadrado vermelho */
            height: 400px !important;  /* ajuste para a altura do quadrado vermelho */
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 300 !important;    
            text-align: center;
            overflow: hidden;
            background: none;
        }}
    .mensagem-box span {{
        font-family: 'Luckiest Guy', cursive, Arial, sans-serif;
        color: #ffe97b;
        font-size: 1.5em !important;
        word-break: break-word;
        line-height: 1.1;
        text-shadow: 2px 2px 8px #00000060;
        max-width: 100%;
        max-height: 100%;
        display: block;
    }}
        @media (max-width: 700px) {{
            .mensagem-box {{
                width: 90vw;
                height: 70px;
            }}
            .mensagem-box span {{
                font-size: 1em;
            }}
        }}
    </style>
</head>
<body>
    <img src="../imagem/fundo.png" alt="Fundo" class="img-fundo">
    <img src="../imagem/meio1.png" alt="Imagem do meio" class="imagem-meio">
    <img src="../imagem/bordacima.png" alt="Borda superior" class="borda-topo">
    <img src="../imagem/bordabaixo.png" alt="Borda inferior" class="borda-baixo">
    <div class="mensagem-box" style="display: flex; flex-direction: column; align-items: center;">
        <span id="mensagem">Que pena! O País das Maravilhas sentirá sua falta nessa aventura inesquecível.</span>
        <a href="#" onclick="resetChoice()" style="margin-top: 10px; color: #ffe97b; font-size: 0.8em;">Mudou de ideia? Clique aqui!</a>
    </div>
    <script>
        const RENDER_URL = 'https://aniverlaura.onrender.com';
        let urlParams = new URLSearchParams(window.location.search);
        let nome = urlParams.get('nome') || "{nome}";
        async function resetChoice() {{
            // Reset in backend
            if (RENDER_URL) {{
                try {{
                    await fetch(`${{RENDER_URL}}/reset`, {{
                        method: 'POST',
                        headers: {{'Content-Type': 'application/json'}},
                        body: JSON.stringify({{ nome }})
                    }});
                }} catch (e) {{
                    console.warn('Erro ao resetar no backend:', e);
                }}
            }}
            // Reset in localStorage
            let choices = JSON.parse(localStorage.getItem('choices')) || {{}};
            if (choices[nome]) {{
                choices[nome].resets = (choices[nome].resets || 0) + 1;
                choices[nome].choice = null;
                localStorage.setItem('choices', JSON.stringify(choices));
            }}
            window.location.href = 'index.html';
        }}
    </script>
</body>
</html>
"""

# Caminho base do projeto (ajuste se necessário)
base_dir = os.path.dirname(os.path.abspath(__file__))

def sanitize_folder_name(name: str, max_length: int = 100) -> str:
    """Return a filesystem-safe folder name for Windows/Unix by replacing
    characters that are not allowed on Windows and trimming trailing dots/spaces.
    Keeps accents and most punctuation (replaces only <>:\\"/\\|?*).
    """
    # Characters invalid on Windows file names
    invalid_chars = '<>:"/\\|?*'
    safe = ''.join('_' if c in invalid_chars else c for c in name)
    # Strip trailing dots and spaces (Windows ignores them)
    safe = safe.rstrip('. ')
    # Limit length
    if len(safe) > max_length:
        safe = safe[:max_length]
    # Collapse multiple spaces to single
    safe = ' '.join(safe.split())
    # Replace spaces with underscore as requested
    safe = safe.replace(' ', '_')
    # If empty, fallback
    if not safe:
        safe = 'convidado'
    return safe

for nome in nomes:
    safe_name = sanitize_folder_name(nome)
    # Try creating with underscores; if fails, try with hyphens
    pasta = os.path.join(base_dir, safe_name)
    try:
        os.makedirs(pasta, exist_ok=True)
    except OSError:
        # Fallback: replace underscores with hyphens
        safe_name_alt = safe_name.replace('_', '-')
        pasta = os.path.join(base_dir, safe_name_alt)
        os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_index.format(nome=nome))

    # Gerar Sim.html
    with open(os.path.join(pasta, "Sim.html"), "w", encoding="utf-8") as f:
        f.write(html_sim.format(nome=nome))

    # Gerar Nao.html
    with open(os.path.join(pasta, "Nao.html"), "w", encoding="utf-8") as f:
        f.write(html_nao.format(nome=nome))

print("Convites gerados com sucesso!")
