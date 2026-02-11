# 📘 Manual do Treinador do Robô

Você agora tem um funcionário digital (o Agente). Ele sabe mexer no mouse e teclado, mas não conhece as regras do seu trabalho. 

**Sua responsabilidade é criar os "Manuais de Instrução" para ele.**

---

## 🚀 O Que Você Precisa Fazer (Passo a Passo)

Para ensinar uma tarefa nova (ex: "Emitir Nota Fiscal"), você deve criar uma pasta dentro de `knowledge/` e colocar duas coisas para cada passo: **um Print** e **uma Explicação**.

### 1. Tire o Print (O "Olho")
1.  Abra a tela do sistema que você quer ensinar.
2.  Tire um print (screenshot).
3.  **IMPORTANTE:** Abra o print no Paint ou editor de imagens e **desenhe um círculo vermelho** ou uma **seta** indicando onde o robô deve clicar ou ler.
4.  Salve o arquivo na pasta com um número sequencial.
    *   Exemplo: `01_tela_inicial.png`

### 2. Escreva a Explicação (O "Cérebro")
Para cada print, crie um arquivo de texto simples (bloco de notas) com o **mesmo nome** do print, mas com final `.md`.
*   Exemplo: `01_tela_inicial.md`

Dentro desse arquivo, escreva como se estivesse ensinando um estagiário recém-chegado:

> **Exemplo do que escrever no arquivo:**
> 
> "Nesta tela, verifique se o sistema carregou. Se estiver tudo ok, clique no campo de Login circulado em vermelho, digite 'admin' e aperte TAB."

---

## 📂 Como Organizar as Pastas

Tudo acontece dentro da pasta `knowledge`. Veja este exemplo de uma tarefa de **Login**:

```text
knowledge/
└── login_no_sistema/           <-- Nome da Tarefa
    ├── 01_abrir_site.png       <-- Print do passo 1
    ├── 01_abrir_site.md        <-- Explicação do passo 1
    ├── 02_digitar_senha.png    <-- Print do passo 2
    └── 02_digitar_senha.md     <-- Explicação do passo 2
```

---

## 🤖 Como Mandar o Robô Trabalhar

Depois de criar a pasta e os arquivos, basta abrir o terminal e rodar o comando dizendo o nome da pasta que você criou.

**Exemplo:**
Se você criou a pasta `login_no_sistema`, digite:

```bash
python main.py login_no_sistema
```

O robô vai ler seus prints, ler seus textos, olhar para a tela dele e executar exatamente o que você ensinou.

---

## 💡 Dicas de Ouro

1.  **Seja Visual:** O robô adora círculos vermelhos. Eles ajudam ele a achar o botão rápido.
2.  **Seja Claro:** No texto, use verbos diretos: "Clique", "Espere", "Digite", "Verifique".
3.  **Imprevistos:** Se aparecer um erro na tela, o robô vai parar e te avisar. Você pode criar um passo ensinando ele a fechar o erro se quiser.
