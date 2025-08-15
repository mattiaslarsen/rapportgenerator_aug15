# 🎯 Rapportgenerator - Makefile
# Aktivera venv först: source .venv/bin/activate

.PHONY: help app sync clean env

help: ## 📖 Visa tillgängliga kommandon
	@echo "🎯 Rapportgenerator - Kommandon:"
	@echo ""
	@echo "🌱 env           - Skapa venv med uv"
	@echo "🚀 app           - Starta Streamlit-appen"
	@echo "📦 sync          - Installera dependencies med uv"
	@echo "🧹 clean         - Rensa cache och temp-filer"
	@echo ""
	@echo "💡 Tips: Aktivera venv först med 'source .venv/bin/activate'"

env: ## 🌱 Skapa venv med uv
	@echo "🌱 Skapar venv med uv..."
	uv venv
	@echo "✅ Venv skapat! Aktivera med: source .venv/bin/activate"

app: ## 🚀 Starta Streamlit-appen
	@echo "🚀 Startar Streamlit-appen..."
	@echo "📱 Öppna: http://localhost:8501"
	@echo "🛑 Stoppa med Ctrl+C"
	PYTHONPATH=. streamlit run streamlit_app/app.py --server.port 8501 --server.address localhost

sync: ## 📦 Installera dependencies med uv
	@echo "📦 Installerar dependencies med uv..."
	uv pip install -r requirements.txt

clean: ## 🧹 Rensa cache och temp-filer
	@echo "🧹 Rensar cache..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
	@find . -type d -name "*.egg-info" -exec rm -rf {} +
	@echo "✅ Cache rensad!"
