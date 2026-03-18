import time
import random
from playwright.sync_api import sync_playwright

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA = r"C:\Users\user\AppData\Local\Microsoft\Edge\User Data"

def pesquisas_aleatorias():
    palavras = [
        "tecnologia", "clima hoje", "jogos retrô", "notícias de hoje", "história do brasil",
        "intel", "nvidia", "python", "javascript", "geografia", "curiosidades do mundo",
        "animes", "mangá", "energia solar", "universo", "astronomia", "engenharia civil",
        "carros antigos", "gatos fofos", "cachorros", "filmes lançamentos",
        "economia brasil", "internet fibra", "inteligência artificial",
        "computadores", "programação iniciante", "juazeiro bahia", "salvador bahia",
        "clima amanhã", "cinema"
    ]
    random.shuffle(palavras)
    return palavras

def pesquisar():
    pesquisas = pesquisas_aleatorias()
    total = 30

    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            USER_DATA,
            headless=False,
            executable_path=EDGE_PATH
        )

        page = navegador.new_page()

        # Abre a página que sempre contém o campo
        page.goto("https://www.bing.com/search?q=", timeout=100000)

        print("\n🔵 Início das pesquisas...\n")

        campo = page.wait_for_selector("textarea#sb_form_q", timeout=15000)

        for i in range(total):
            termo = pesquisas[i]
            print(f"🔍 Pesquisa {i+1}/{total}: {termo}")

            campo.click()
            campo.fill(termo)
            page.keyboard.press("Enter")

            # Espera humana (mais lento agora)
            time.sleep(random.uniform(10.5, 15.3))

            # Espera o carregamento total antes de mudar de página
            page.wait_for_load_state("networkidle")

            # Volta para a página que tem o textarea SEMPRE
            page.goto("https://www.bing.com/search?q=", timeout=100000)
            campo = page.wait_for_selector("textarea#sb_form_q", timeout=15000)

        print("\n✔ Todas as pesquisas concluídas!")
        navegador.close()


if __name__ == "__main__":
    pesquisar()
