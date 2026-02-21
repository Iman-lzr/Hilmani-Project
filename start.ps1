# start.ps1
Write-Host "🚀 Démarrage de l'environnement ENT..." -ForegroundColor Green

# 1. Aller dans le bon dossier
Set-Location C:\Users\Lenovo\Desktop\hilmaniproject

# 2. Activer l'environnement virtuel (tu dois voir (venv) apparaître)
venv\Scripts\activate

# 3. Vérifier/démarrer le conteneur Keycloak
$keycloak = docker ps -q -f name=keycloak-ent
if (-not $keycloak) {
    Write-Host "🔄 Démarrage de Keycloak..." -ForegroundColor Yellow
    docker start keycloak-ent 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "⚙️ Création du conteneur Keycloak..." -ForegroundColor Yellow
        docker run -d --name keycloak-ent -p 8080:8080 `
          -e KC_BOOTSTRAP_ADMIN_USERNAME=admin `
          -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin `
          quay.io/keycloak/keycloak:26.1.4 start-dev
    }
}

# 4. Attendre que Keycloak soit prêt
Write-Host "⏳ Attente du démarrage de Keycloak..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# 5. Afficher les infos et lancer le serveur
Write-Host "✅ Environnement prêt !" -ForegroundColor Green
Write-Host "   📊 Keycloak Admin : http://localhost:8080/admin (admin/admin)" -ForegroundColor Cyan
Write-Host "   🚀 Serveur FastAPI : http://localhost:8000" -ForegroundColor Green
Write-Host "   📚 Documentation API: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "📝 Démarrage du serveur (ne ferme pas cette fenêtre)..." -ForegroundColor Yellow

# Lancer le serveur
uvicorn app.main:app --reload