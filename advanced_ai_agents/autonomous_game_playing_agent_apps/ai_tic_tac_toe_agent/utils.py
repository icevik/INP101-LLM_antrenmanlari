from typing import List, Optional, Tuple

import streamlit as st

# Oyuncular için sabitleri tanımla
X_PLAYER = "X"
O_PLAYER = "O"
EMPTY = " "


class TicTacToeBoard:
    def __init__(self):
        # Boş 3x3 tahta oluştur
        self.board = [[EMPTY for _ in range(3)] for _ in range(3)]
        self.current_player = X_PLAYER

    def make_move(self, row: int, col: int) -> Tuple[bool, str]:
        """
        Tahtada hamle yap.

        Args:
            row (int): Satır indeksi (0-2)
            col (int): Sütun indeksi (0-2)

        Returns:
            Tuple[bool, str]: (Başarı durumu, Mevcut tahta durumu veya hata mesajı)
        """
        # Hamle koordinatlarını doğrula
        if not (0 <= row <= 2 and 0 <= col <= 2):
            return (
                False,
                "Geçersiz hamle: Konum sınırlar dışında. Lütfen 0 ile 2 arasında satır ve sütun seçin.",
            )

        # Konumun dolu olup olmadığını kontrol et
        if self.board[row][col] != EMPTY:
            return False, f"Geçersiz hamle: Konum ({row}, {col}) zaten dolu."

        # Hamleyi yap
        self.board[row][col] = self.current_player

        # Tahta durumunu al
        board_state = self.get_board_state()

        # Oyuncuyu değiştir
        self.current_player = O_PLAYER if self.current_player == X_PLAYER else X_PLAYER

        return True, f"Hamle başarılı!\n{board_state}"

    def get_board_state(self) -> str:
        """
        Mevcut tahta durumunun string temsilini döndürür.
        """
        board_str = "\n-------------\n"
        for row in self.board:
            board_str += f"| {' | '.join(row)} |\n-------------\n"
        return board_str

    def check_winner(self) -> Optional[str]:
        """
        Kazanan olup olmadığını kontrol et.

        Returns:
            Optional[str]: Kazanan oyuncu (X veya O) veya kazanan yoksa None
        """
        # Satırları kontrol et
        for row in self.board:
            if row.count(row[0]) == 3 and row[0] != EMPTY:
                return row[0]

        # Sütunları kontrol et
        for col in range(3):
            column = [self.board[row][col] for row in range(3)]
            if column.count(column[0]) == 3 and column[0] != EMPTY:
                return column[0]

        # Çaprazları kontrol et
        diagonal1 = [self.board[i][i] for i in range(3)]
        if diagonal1.count(diagonal1[0]) == 3 and diagonal1[0] != EMPTY:
            return diagonal1[0]

        diagonal2 = [self.board[i][2 - i] for i in range(3)]
        if diagonal2.count(diagonal2[0]) == 3 and diagonal2[0] != EMPTY:
            return diagonal2[0]

        return None

    def is_board_full(self) -> bool:
        """
        Tahtanın dolu olup olmadığını kontrol et (beraberlik durumu).
        """
        return all(cell != EMPTY for row in self.board for cell in row)

    def get_valid_moves(self) -> List[Tuple[int, int]]:
        """
        Geçerli hamleleri (boş konumları) listele.

        Returns:
            List[Tuple[int, int]]: Geçerli hamleleri temsil eden (satır, sütun) tuple'larının listesi
        """
        valid_moves = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == EMPTY:
                    valid_moves.append((row, col))
        return valid_moves

    def get_game_state(self) -> Tuple[bool, str]:
        """
        Mevcut oyun durumunu al.

        Returns:
            Tuple[bool, str]: (oyun_bitti_mi, durum_mesajı)
        """
        winner = self.check_winner()
        if winner:
            return True, f"Oyuncu {winner} kazandı!"

        if self.is_board_full():
            return True, "Berabere!"

        return False, "Oyun devam ediyor"


def display_board(board: TicTacToeBoard):
    """Tic Tac Toe tahtasını Streamlit kullanarak göster"""
    board_html = '<div class="game-board">'

    for i in range(3):
        for j in range(3):
            cell_value = board.board[i][j]
            board_html += f'<div class="board-cell">{cell_value}</div>'

    board_html += "</div>"
    st.markdown(board_html, unsafe_allow_html=True)


def show_agent_status(agent_name: str, status: str):
    """Mevcut ajan durumunu göster"""
    st.markdown(
        f"""<div class="agent-status">
            🤖 <b>{agent_name}</b>: {status}
        </div>""",
        unsafe_allow_html=True,
    )


def create_mini_board_html(
    board_state: list, highlight_pos: tuple = None, is_player1: bool = True
) -> str:
    """Oyuncuya özel vurgulamalı mini tahta için HTML oluştur"""
    html = '<div class="mini-board">'
    for i in range(3):
        for j in range(3):
            highlight = (
                f"highlight player{1 if is_player1 else 2}"
                if highlight_pos and (i, j) == highlight_pos
                else ""
            )
            html += f'<div class="mini-cell {highlight}">{board_state[i][j]}</div>'
    html += "</div>"
    return html


def display_move_history():
    """İki sütunda mini tahtalarla hamle geçmişini göster"""
    st.markdown(
        '<h3 style="margin-bottom: 30px;">📜 Oyun Geçmişi</h3>',
        unsafe_allow_html=True,
    )
    history_container = st.empty()

    if "move_history" in st.session_state and st.session_state.move_history:
        # Hamleleri oyuncu 1 ve oyuncu 2 hamlelerine ayır
        p1_moves = []
        p2_moves = []
        current_board = [[" " for _ in range(3)] for _ in range(3)]

        # Önce tüm hamleleri işle
        for move in st.session_state.move_history:
            row, col = map(int, move["move"].split(","))
            is_player1 = "Oyuncu 1" in move["player"]
            symbol = "X" if is_player1 else "O"
            current_board[row][col] = symbol
            board_copy = [row[:] for row in current_board]

            move_html = f"""<div class="move-entry player{1 if is_player1 else 2}">
                {create_mini_board_html(board_copy, (row, col), is_player1)}
                <div class="move-info">
                    <div class="move-number player{1 if is_player1 else 2}">Hamle #{move["number"]}</div>
                    <div>{move["player"]}</div>
                    <div style="font-size: 0.9em; color: #888">Konum: ({row}, {col})</div>
                </div>
            </div>"""

            if is_player1:
                p1_moves.append(move_html)
            else:
                p2_moves.append(move_html)

        max_moves = max(len(p1_moves), len(p2_moves))
        history_content = '<div class="history-grid">'

        # Sol sütun (Oyuncu 1)
        history_content += '<div class="history-column-left">'
        for i in range(max_moves):
            entry_html = ""
            # Oyuncu 1 hamlesi
            if i < len(p1_moves):
                entry_html += p1_moves[i]
            history_content += entry_html
        history_content += "</div>"

        # Sağ sütun (Oyuncu 2)
        history_content += '<div class="history-column-right">'
        for i in range(max_moves):
            entry_html = ""
            # Oyuncu 2 hamlesi
            if i < len(p2_moves):
                entry_html += p2_moves[i]
            history_content += entry_html
        history_content += "</div>"

        history_content += "</div>"

        # İçeriği göster
        history_container.markdown(history_content, unsafe_allow_html=True)
    else:
        history_container.markdown(
            """<div style="text-align: center; color: #666; padding: 20px;">
                Henüz hamle yok. Geçmişi görmek için oyunu başlatın!
            </div>""",
            unsafe_allow_html=True,
        )


CUSTOM_CSS = """
<style>
/* Ana Stiller */
.main-title {
    text-align: center;
    background: linear-gradient(45deg, #FF4B2B, #FF416C);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 3em;
    font-weight: bold;
    padding: 0.5em 0;
}
.subtitle {
    text-align: center;
    color: #666;
    margin-bottom: 1em;
}
.game-board {
    display: grid;
    grid-template-columns: repeat(3, 80px);
    gap: 5px;
    justify-content: center;
    margin: 1em auto;
    background: #666;
    padding: 5px;
    border-radius: 8px;
    width: fit-content;
}
.board-cell {
    width: 80px;
    height: 80px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2em;
    font-weight: bold;
    background-color: #2b2b2b;
    color: #fff;
    transition: all 0.3s ease;
    margin: 0;
    padding: 0;
}
.board-cell:hover {
    background-color: #3b3b3b;
}
.agent-status {
    background-color: #1e1e1e;
    border-left: 4px solid #4CAF50;
    padding: 10px;
    margin: 10px auto;
    border-radius: 4px;
    max-width: 600px;
    text-align: center;
}
.agent-thinking {
    display: flex;
    justify-content: center;
    background-color: #2b2b2b;
    padding: 10px;
    border-radius: 5px;
    margin: 10px auto;
    border-left: 4px solid #FFA500;
    max-width: 600px;
}
.move-history {
    background-color: #2b2b2b;
    padding: 15px;
    border-radius: 10px;
    margin: 10px 0;
}
.thinking-container {
    position: fixed;
    bottom: 20px;
    left: 50%;
    z-index: 1000;
    min-width: 300px;
}
.agent-thinking {
    background-color: rgba(43, 43, 43, 0.95);
    border: 1px solid #4CAF50;
    box-shadow: 0 2px 10px rgba(0,0,0,0.3);
}

/* Hamle Geçmişi Güncellemeleri */
.history-header {
    text-align: center;
    margin-bottom: 30px;
}

.history-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px; /* Sütunlar arası boşluğu kontrol eder */
    width: 100%;
    margin: 0; /* Sol/sağ kenar boşluklarını kaldır */
    padding: 0;
}

.history-column-left,
.history-column-right {
    display: flex;
    flex-direction: column;
    align-items: flex-start; /* Sütunların mevcut alanı düzgün doldurmasını sağlar */
    margin: 0;
    padding: 0;
    width: 100%;
}

.move-entry {
    display: flex;
    align-items: center;
    padding: 12px;
    margin: 8px 0;
    background-color: #2b2b2b;
    border-radius: 4px;
    width: 100%; /* Sabit genişliği kaldırıldı, böylece girişler sütunu kaplar */
    box-sizing: border-box;
}

.move-entry.player1 {
    border-left: 4px solid #4CAF50;
}

.move-entry.player2 {
    border-left: 4px solid #f44336;
}

/* Hamleler içindeki mini-tahta stilleri */
.mini-board {
    display: grid;
    grid-template-columns: repeat(3, 25px);
    gap: 2px;
    background: #444;
    padding: 2px;
    border-radius: 4px;
    margin-right: 15px;
}

.mini-cell {
    width: 25px;
    height: 25px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: bold;
    background-color: #2b2b2b;
    color: #fff;
}

.mini-cell.highlight.player1 {
    background-color: #4CAF50;
    color: white;
}

.mini-cell.highlight.player2 {
    background-color: #f44336;
    color: white;
}

/* Hamle bilgisi stilleri */
.move-info {
    flex-grow: 1;
    padding-left: 12px;
}

.move-number {
    font-weight: bold;
    margin-right: 10px;
}

.move-number.player1 {
    color: #4CAF50;
}

.move-number.player2 {
    color: #f44336;
}
</style>
"""
