import nest_asyncio
import streamlit as st
from agents import get_tic_tac_toe_players
from agno.utils.log import logger
from utils import (
    CUSTOM_CSS,
    TicTacToeBoard,
    display_board,
    display_move_history,
    show_agent_status,
)

nest_asyncio.apply()

# Sayfa yapılandırması
st.set_page_config(
    page_title="Ajan Tic Tac Toe",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Özel CSS'i yükle
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def main():
    ####################################################################
    # Uygulama başlığı
    ####################################################################
    st.markdown(
        "<h1 class='main-title'>Ajanların Tic Tac Toe Oynamasını İzle</h1>",
        unsafe_allow_html=True,
    )

    ####################################################################
    # Oturum durumunu başlat
    ####################################################################
    if "game_started" not in st.session_state:
        st.session_state.game_started = False
        st.session_state.game_paused = False
        st.session_state.move_history = []

    with st.sidebar:
        st.markdown("### Oyun Kontrolleri")
        model_options = {
            "gpt-4o": "openai:gpt-4o",
            "o3-mini": "openai:o3-mini",
            "claude-3.5": "anthropic:claude-3-5-sonnet",
            "claude-3.7": "anthropic:claude-3-7-sonnet",
            "claude-3.7-thinking": "anthropic:claude-3-7-sonnet-thinking",
            "gemini-flash": "google:gemini-2.0-flash",
            "gemini-pro": "google:gemini-2.0-pro-exp-02-05",
            "llama-3.3": "groq:llama-3.3-70b-versatile",
        }
        ################################################################
        # Model seçimi
        ################################################################
        selected_p_x = st.selectbox(
            "X Oyuncusunu Seç",
            list(model_options.keys()),
            index=list(model_options.keys()).index("claude-3.7-thinking"),
            key="model_p1",
        )
        selected_p_o = st.selectbox(
            "O Oyuncusunu Seç",
            list(model_options.keys()),
            index=list(model_options.keys()).index("o3-mini"),
            key="model_p2",
        )

        ################################################################
        # Oyun kontrolleri
        ################################################################
        col1, col2 = st.columns(2)
        with col1:
            if not st.session_state.game_started:
                if st.button("▶️ Oyunu Başlat"):
                    st.session_state.player_x, st.session_state.player_o = (
                        get_tic_tac_toe_players(
                            model_x=model_options[selected_p_x],
                            model_o=model_options[selected_p_o],
                            debug_mode=True,
                        )
                    )
                    st.session_state.game_board = TicTacToeBoard()
                    st.session_state.game_started = True
                    st.session_state.game_paused = False
                    st.session_state.move_history = []
                    st.rerun()
            else:
                game_over, _ = st.session_state.game_board.get_game_state()
                if not game_over:
                    if st.button(
                        "⏸️ Duraklat" if not st.session_state.game_paused else "▶️ Devam Et"
                    ):
                        st.session_state.game_paused = not st.session_state.game_paused
                        st.rerun()
        with col2:
            if st.session_state.game_started:
                if st.button("🔄 Yeni Oyun"):
                    st.session_state.player_x, st.session_state.player_o = (
                        get_tic_tac_toe_players(
                            model_x=model_options[selected_p_x],
                            model_o=model_options[selected_p_o],
                            debug_mode=True,
                        )
                    )
                    st.session_state.game_board = TicTacToeBoard()
                    st.session_state.game_paused = False
                    st.session_state.move_history = []
                    st.rerun()

    ####################################################################
    # Mevcut modelleri gösteren başlık
    ####################################################################
    if st.session_state.game_started:
        st.markdown(
            f"<h3 style='color:#87CEEB; text-align:center;'>{selected_p_x} vs {selected_p_o}</h3>",
            unsafe_allow_html=True,
        )

    ####################################################################
    # Ana oyun alanı
    ####################################################################
    if st.session_state.game_started:
        game_over, status = st.session_state.game_board.get_game_state()

        display_board(st.session_state.game_board)

        # Oyun durumunu göster (kazanan/berabere/mevcut oyuncu)
        if game_over:
            winner_player = (
                "X" if "X wins" in status else "O" if "O wins" in status else None
            )
            if winner_player:
                winner_num = "1" if winner_player == "X" else "2"
                winner_model = selected_p_x if winner_player == "X" else selected_p_o
                st.success(f"🏆 Oyun Bitti! Oyuncu {winner_num} ({winner_model}) kazandı!")
            else:
                st.info("🤝 Oyun Bitti! Berabere!")
        else:
            # Mevcut oyuncu durumunu göster
            current_player = st.session_state.game_board.current_player
            player_num = "1" if current_player == "X" else "2"
            current_model_name = selected_p_x if current_player == "X" else selected_p_o

            show_agent_status(
                f"Oyuncu {player_num} ({current_model_name})",
                "Sıra sizde",
            )

        display_move_history()

        if not st.session_state.game_paused and not game_over:
            # Düşünme göstergesi
            st.markdown(
                f"""<div class="thinking-container">
                    <div class="agent-thinking">
                        <div style="margin-right: 10px; display: inline-block;">🔄</div>
                        Oyuncu {player_num} ({current_model_name}) düşünüyor...
                    </div>
                </div>""",
                unsafe_allow_html=True,
            )

            valid_moves = st.session_state.game_board.get_valid_moves()

            current_agent = (
                st.session_state.player_x
                if current_player == "X"
                else st.session_state.player_o
            )
            response = current_agent.run(
                f"""\
Mevcut tahta durumu:\n{st.session_state.game_board.get_board_state()}\n
Geçerli hamleler (satır, sütun): {valid_moves}\n
Yukarıdaki geçerli hamlelerden birini seçin.
Sadece satır ve sütun için iki sayı ile yanıt verin, örn. "1 2".""",
                stream=False,
            )

            try:
                import re

                numbers = re.findall(r"\d+", response.content if response else "")
                row, col = map(int, numbers[:2])
                success, message = st.session_state.game_board.make_move(row, col)

                if success:
                    move_number = len(st.session_state.move_history) + 1
                    st.session_state.move_history.append(
                        {
                            "number": move_number,
                            "player": f"Oyuncu {player_num} ({current_model_name})",
                            "move": f"{row},{col}",
                        }
                    )

                    logger.info(
                        f"Hamle {move_number}: Oyuncu {player_num} ({current_model_name}) ({row}, {col}) konumuna yerleşti"
                    )
                    logger.info(
                        f"Tahta durumu:\n{st.session_state.game_board.get_board_state()}"
                    )

                    # Hamle sonrası oyun durumunu kontrol et
                    game_over, status = st.session_state.game_board.get_game_state()
                    if game_over:
                        logger.info(f"Oyun Bitti - {status}")
                        if "wins" in status:
                            st.success(f"🏆 Oyun Bitti! {status}")
                        else:
                            st.info(f"🤝 Oyun Bitti! {status}")
                        st.session_state.game_paused = True
                    st.rerun()
                else:
                    logger.error(f"Geçersiz hamle denemesi: {message}")
                    response = current_agent.run(
                        f"""\
Geçersiz hamle: {message}

Mevcut tahta durumu:\n{st.session_state.game_board.get_board_state()}\n
Geçerli hamleler (satır, sütun): {valid_moves}\n
Lütfen yukarıdaki listeden geçerli bir hamle seçin.
Sadece satır ve sütun için iki sayı ile yanıt verin, örn. "1 2".""",
                        stream=False,
                    )
                    st.rerun()

            except Exception as e:
                logger.error(f"Hamle işlenirken hata: {str(e)}")
                st.error(f"Hamle işlenirken hata: {str(e)}")
                st.rerun()
    else:
        st.info("👈 Başlamak için 'Oyunu Başlat' düğmesine basın!")

    ####################################################################
    # Hakkında bölümü
    ####################################################################
    st.sidebar.markdown(f"""
    ### 🎮 Ajan Tic Tac Toe Savaşı
    İki ajanın gerçek zamanlı olarak yarışmasını izleyin!

    **Mevcut Oyuncular:**
    * 🔵 X Oyuncusu: `{selected_p_x}`
    * 🔴 O Oyuncusu: `{selected_p_o}`

    **Nasıl Çalışır:**
    Her Ajan tahtayı analiz eder ve stratejik düşünme kullanarak:
    * 🏆 Kazanma hamlelerini bulur
    * 🛡️ Rakip zaferlerini engeller
    * ⭐ Stratejik pozisyonları kontrol eder
    * 🤔 Birden fazla hamle önceden planlar

    Streamlit ve Agno ile oluşturuldu
    """)


if __name__ == "__main__":
    main()
