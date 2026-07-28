# 🎙️ AudioDocs Pro

**AudioDocs Pro** é uma aplicação desktop corporativa desenvolvida em Python para converter documentos extensos (PDF e Word) em áudio de alta qualidade utilizando Inteligência Artificial (TTS - Text-to-Speech).

O projeto foi desenhado utilizando **Clean Architecture (MVC)**, garantindo código modular, escalável e de fácil manutenção, com processamento assíncrono para suportar documentos massivos sem congelar a interface gráfica.

## ✨ Funcionalidades Principais

*   **Extração Inteligente:** Leitura de PDFs (`PyMuPDF`) e arquivos Word (`python-docx`) preservando parágrafos e ignorando formatações irrelevantes.
*   **Conversão Neural de Voz:** Integração com Microsoft Edge TTS para vozes hiper-realistas (sem necessidade de API Key).
*   **Multithreading:** Processamento de áudio em background, mantendo a interface responsiva durante conversões longas.
*   **Divisão de Chunks:** Divisão inteligente de textos grandes para evitar estouro de memória e otimizar requisições de IA.
*   **Histórico Local:** Banco de dados SQLite embarcado para registrar histórico de conversões e metadados.
*   **Interface Moderna:** GUI desenvolvida com `CustomTkinter`, suportando Dark Mode e design responsivo.

## 🛠️ Tecnologias e Arquitetura

*   **Linguagem:** Python 3.9+
*   **GUI:** CustomTkinter
*   **Extração de Dados:** PyMuPDF (fitz), pdfplumber, python-docx
*   **IA e Áudio:** edge-tts, pydub, ffmpeg
*   **Arquitetura:** MVC (Model-View-Controller) / Clean Code / SOLID

## 📂 Estrutura do Projeto

O projeto segue uma rigorosa separação de responsabilidades:

```text
AudioDocs_Pro/
├── project/
│   ├── config/        # Gerenciamento de preferências (JSON)
│   ├── controllers/   # Orquestração entre UI e Serviços
│   ├── database/      # Camada de persistência (SQLite)
│   ├── gui/           # Interface do Usuário (Views)
│   ├── services/      # Lógica de Negócios (Domínio) e Integrações (TTS)
│   └── utils/         # Utilitários (Logs)