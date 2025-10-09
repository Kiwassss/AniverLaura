@echo off
echo Instalando dependencias...
npm install

echo.
echo Para deploy no Render:
echo 1. Va para https://render.com e faca login
echo 2. Clique em "New" > "Web Service"
echo 3. Conecte seu repositorio GitHub/GitLab
echo 4. Configure:
echo    - Runtime: Node
echo    - Build Command: npm install
echo    - Start Command: npm start
echo 5. Crie um banco PostgreSQL no Render (New > PostgreSQL)
echo 6. No Web Service, adicione env var: DATABASE_URL com a string de conexao do banco
echo 7. Deploy!
echo.
echo Substitua 'https://SEU_SERVICO.onrender.com' no index.html das pastas com a URL do seu servico.
echo.
pause
