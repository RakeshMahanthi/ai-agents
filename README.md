# 🪷 Telugu Kavitha – AI-Powered Telugu Poetry Writer

**Telugu Kavitha** is an AI-powered Telugu poetry writing application built using Python, Streamlit, and [Sarvam AI](https://www.sarvam.ai/).

The application transforms your thoughts, emotions, and ideas into original Telugu poetry. Whether you want to write about love, friendship, nature, nostalgia, or life, Telugu Kavitha helps bring your imagination to life through the beauty of the Telugu language.

## ✨ Features

- **AI-Powered Poetry Generation:** Generate original Telugu poems using Sarvam AI.
- **Multiple Themes:** Write poetry about love, sadness, happiness, nostalgia, nature, inspiration, and philosophy.
- **Different Writing Styles:** Choose between simple Telugu, literary Telugu, emotional writing, modern poetry, and traditional styles.
- **Multiple Poetic Forms:** Generate free verse, songs, traditional poetry, and short poems.
- **Customizable Length:** Choose short, medium, or long poems.
- **Interactive Poetry Refinement:** Improve generated poems using natural-language instructions.
- **Download Poems:** Save your generated poetry as a text file.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web-based user interface |
| Sarvam AI | Telugu poetry generation |
| Sarvam Chat Completions API | AI model integration |
| python-dotenv | Environment variable management |

## 🏗️ Architecture

The application follows a simple AI-powered generation and refinement workflow.

```text
                  User
                   |
                   v
          +------------------+
          |  Streamlit UI    |
          +------------------+
                   |
                   v
          +------------------+
          |  Poetry Agent    |
          +------------------+
                   |
             User Prompt
                   |
                   v
          +------------------+
          |    Sarvam AI     |
          |   Poet Model     |
          +------------------+
                   |
              First Draft
                   |
                   v
          +------------------+
          |  Poetry