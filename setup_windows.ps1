# Configuration du projet IDS MLOps pour Windows
Write-Host "Configuration du projet IDS MLOps pour Windows..." -ForegroundColor Green

# Créer les dossiers
Write-Host ""
Write-Host "Creation des dossiers..." -ForegroundColor Cyan
$folders = @(
    "data\raw",
    "data\processed",
    "notebooks",
    "models",
    "src",
    "tests",
    "logs",
    ".github\workflows"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path $folder | Out-Null
    Write-Host "  OK $folder" -ForegroundColor Gray
}

# Créer les fichiers Python
Write-Host ""
Write-Host "Creation des fichiers Python..." -ForegroundColor Cyan
$pythonFiles = @(
    "src\__init__.py",
    "src\preprocessing.py",
    "src\train.py",
    "src\model_registry.py",
    "src\evaluate.py",
    "src\api.py",
    "tests\__init__.py",
    "tests\test_api.py",
    "tests\test_preprocessing.py"
)

foreach ($file in $pythonFiles) {
    New-Item -ItemType File -Force -Path $file | Out-Null
    Write-Host "  OK $file" -ForegroundColor Gray
}

# Créer les fichiers de configuration
Write-Host ""
Write-Host "Creation des fichiers de configuration..." -ForegroundColor Cyan
$configFiles = @(
    "config.yaml",
    ".env.example",
    ".gitignore",
    "README.md",
    "SETUP_LOG.md"
)

foreach ($file in $configFiles) {
    New-Item -ItemType File -Force -Path $file | Out-Null
    Write-Host "  OK $file" -ForegroundColor Gray
}

# Créer .gitkeep
Write-Host ""
Write-Host "Creation des .gitkeep..." -ForegroundColor Cyan
$gitkeepFiles = @(
    "data\raw\.gitkeep",
    "data\processed\.gitkeep",
    "models\.gitkeep",
    "logs\.gitkeep"
)

foreach ($file in $gitkeepFiles) {
    New-Item -ItemType File -Force -Path $file | Out-Null
    Write-Host "  OK $file" -ForegroundColor Gray
}

Write-Host ""
Write-Host "Structure du projet creee avec succes !" -ForegroundColor Green
Write-Host ""
Write-Host "Prochaines etapes:" -ForegroundColor Yellow
Write-Host "  1. Editer les fichiers de configuration"
Write-Host "  2. git init"
Write-Host "  3. git add ."
Write-Host "  4. git commit -m Initial setup"