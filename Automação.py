from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# 📁 Caminho da pasta onde o arquivo será salvo
pasta_download = r"C:\Users\adryano.pitanga\Downloads\Dados"

# 🔥 MODELO 1 — Remover um arquivo específico antes do download
arquivo_antigo = os.path.join(pasta_download, "ANAC_VDF05112025052002.csv.csv")

if os.path.exists(arquivo_antigo):
    os.remove(arquivo_antigo)
    print(f"🗑️ Arquivo antigo removido: {arquivo_antigo}")
else:
    print("ℹ️ Nenhum arquivo anterior encontrado para excluir.")

# ⚙️ Configurações do Chrome
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": pasta_download,
    "download.prompt_for_download": False,
    "safebrowsing.enabled": True
})

# 🚀 Inicializa o Chrome
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 20)

try:
    # 1️⃣ Abre o site
    driver.get("https://siros.anac.gov.br/SIROS/view/registro/frmConsultaVoos")
    print("🌐 Site aberto. Aguardando os campos aparecerem...")

    # 2️⃣ Campo de destino
    destino = wait.until(EC.presence_of_element_located((By.ID, "MainContent_txtAerodromoDestino")))
    destino.clear()
    destino.send_keys("SBMO")
    print("✈️ Destino preenchido: SBMO")

    # ⏱️ Espera 6 segundos antes de clicar no botão OK
    time.sleep(6)

    # 3️⃣ Botão OK
    botao_ok = wait.until(EC.element_to_be_clickable((By.ID, "MainContent_btnAerodromoDestino")))
    botao_ok.click()
    print("✅ Botão OK clicado!")

    # 4️⃣ Campos de data
    campo_inicio = wait.until(EC.presence_of_element_located((By.ID, "MainContent_txtDtIni")))
    campo_fim = wait.until(EC.presence_of_element_located((By.ID, "MainContent_txtDtFim")))

    campo_inicio.clear()
    campo_inicio.send_keys("01/01/2019")
    campo_fim.clear()
    campo_fim.send_keys("30/12/2026")
    print("📅 Datas preenchidas com sucesso!")

    # 5️⃣ Aguarda o carregamento e clica no botão de download
    time.sleep(10)
    botao_download = wait.until(EC.element_to_be_clickable((By.ID, "MainContent_btnExportar")))
    botao_download.click()
    print(f"💾 Download iniciado — aguardando arquivo na pasta: {pasta_download}")

    # 6️⃣ Aguardar arquivo e renomear
    print("⏳ Aguardando o download do arquivo ANAC_VDF...")
    arquivo_baixado = None

    for _ in range(60):  # tenta por até 60 segundos
        for nome_arquivo in os.listdir(pasta_download):
            if nome_arquivo.startswith("ANAC_VDF") and nome_arquivo.endswith(".csv"):
                arquivo_baixado = nome_arquivo
                break
        if arquivo_baixado:
            time.sleep(3)  # garante que terminou
            caminho_antigo = os.path.join(pasta_download, arquivo_baixado)
            novo_caminho = os.path.join(pasta_download, "ANAC_VDF05112025052002.csv.csv")
            os.rename(caminho_antigo, novo_caminho)
            print(f"✅ Arquivo encontrado e renomeado: {arquivo_baixado}")
            break
        time.sleep(1)
    else:
        print("⚠️ Nenhum arquivo ANAC_VDF encontrado após 60 segundos.")

    input("Pressione ENTER para fechar o navegador...")

except TimeoutException:
    print("❌ Timeout: não foi possível localizar um dos elementos (campo ou botão).")

finally:
    driver.quit()
