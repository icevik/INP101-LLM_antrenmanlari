import chess
import chess.svg
import streamlit as st
from autogen import ConversableAgent, register_function

if "openai_api_key" not in st.session_state:
    st.session_state.openai_api_key = None
if "board" not in st.session_state:
    st.session_state.board = chess.Board()
if "made_move" not in st.session_state:
    st.session_state.made_move = False
if "board_svg" not in st.session_state:
    st.session_state.board_svg = None
if "move_history" not in st.session_state:
    st.session_state.move_history = []
if "max_turns" not in st.session_state:
    st.session_state.max_turns = 5

st.sidebar.title("Satranç Ajanı Yapılandırması")
openai_api_key = st.sidebar.text_input("OpenAI API anahtarınızı girin:", type="password")
if openai_api_key:
    st.session_state.openai_api_key = openai_api_key
    st.sidebar.success("API anahtarı kaydedildi!")

st.sidebar.info("""
Tam bir satranç oyunu için yaklaşık 200'den fazla hamle gerekebilir.
Ancak bu, önemli miktarda API kredisi ve çok fazla zaman tüketecektir.
Demo amaçlı olarak, 5-10 hamle kullanılması önerilir.
""")

max_turns_input = st.sidebar.number_input(
    "Hamle sayısını girin (max_turns):",
    min_value=1,
    max_value=1000,
    value=st.session_state.max_turns,
    step=1
)

if max_turns_input:
    st.session_state.max_turns = max_turns_input
    st.sidebar.success(f"Toplam satranç hamle sayısı {st.session_state.max_turns} olarak ayarlandı!")

st.title("AutoGen Ajanları ile Satranç")

def available_moves() -> str:
    available_moves = [str(move) for move in st.session_state.board.legal_moves]
    return "Mevcut hamleler: " + ",".join(available_moves)

def execute_move(move: str) -> str:
    try:
        chess_move = chess.Move.from_uci(move)
        if chess_move not in st.session_state.board.legal_moves:
            return f"Geçersiz hamle: {move}. Lütfen geçerli hamleleri görmek için available_moves() fonksiyonunu çağırın."
        
        # Tahta durumunu güncelle
        st.session_state.board.push(chess_move)
        st.session_state.made_move = True

        # Tahta görselleştirmesini oluştur ve sakla
        board_svg = chess.svg.board(st.session_state.board,
                                  arrows=[(chess_move.from_square, chess_move.to_square)],
                                  fill={chess_move.from_square: "gray"},
                                  size=400)
        st.session_state.board_svg = board_svg
        st.session_state.move_history.append(board_svg)

        # Taş bilgisini al
        moved_piece = st.session_state.board.piece_at(chess_move.to_square)
        piece_unicode = moved_piece.unicode_symbol()
        piece_type_name = chess.piece_name(moved_piece.piece_type)
        piece_name = piece_type_name.capitalize() if piece_unicode.isupper() else piece_type_name
        
        # Hamle açıklamasını oluştur
        from_square = chess.SQUARE_NAMES[chess_move.from_square]
        to_square = chess.SQUARE_NAMES[chess_move.to_square]
        move_desc = f"{piece_name} ({piece_unicode}) {from_square}'den {to_square}'ye taşındı."
        if st.session_state.board.is_checkmate():
            winner = 'Beyaz' if st.session_state.board.turn == chess.BLACK else 'Siyah'
            move_desc += f"\nŞah Mat! {winner} kazandı!"
        elif st.session_state.board.is_stalemate():
            move_desc += "\nOyun pat ile sonuçlandı!"
        elif st.session_state.board.is_insufficient_material():
            move_desc += "\nOyun sona erdi - mat için yetersiz materyal!"
        elif st.session_state.board.is_check():
            move_desc += "\nŞah!"

        return move_desc
    except ValueError:
        return f"Geçersiz hamle formatı: {move}. Lütfen UCI formatını kullanın (örn., 'e2e4')."

def check_made_move(msg):
    if st.session_state.made_move:
        st.session_state.made_move = False
        return True
    else:
        return False

if st.session_state.openai_api_key:
    try:
        agent_white_config_list = [
            {
                "model": "gpt-4o-mini",
                "api_key": st.session_state.openai_api_key,
            },
        ]

        agent_black_config_list = [
            {
                "model": "gpt-4o-mini",
                "api_key": st.session_state.openai_api_key,
            },
        ]

        agent_white = ConversableAgent(
            name="Ajan_Beyaz",  
            system_message="Sen profesyonel bir satranç oyuncususun ve beyaz taşlarla oynuyorsun. "
            "Önce mevcut hamleleri görmek için available_moves() fonksiyonunu çağır. "
            "Sonra hamle yapmak için execute_move(move) fonksiyonunu çağır.",
            llm_config={"config_list": agent_white_config_list, "cache_seed": None},
        )

        agent_black = ConversableAgent(
            name="Ajan_Siyah",  
            system_message="Sen profesyonel bir satranç oyuncususun ve siyah taşlarla oynuyorsun. "
            "Önce mevcut hamleleri görmek için available_moves() fonksiyonunu çağır. "
            "Sonra hamle yapmak için execute_move(move) fonksiyonunu çağır.",
            llm_config={"config_list": agent_black_config_list, "cache_seed": None},
        )

        game_master = ConversableAgent(
            name="Oyun_Yöneticisi",  
            llm_config=False,
            is_termination_msg=check_made_move,
            default_auto_reply="Lütfen bir hamle yapın.",
            human_input_mode="NEVER",
        )

        register_function(
            execute_move,
            caller=agent_white,
            executor=game_master,
            name="execute_move",
            description="Hamle yapmak için bu aracı çağırın.",
        )

        register_function(
            available_moves,
            caller=agent_white,
            executor=game_master,
            name="available_moves",
            description="Geçerli hamleleri alın.",
        )

        register_function(
            execute_move,
            caller=agent_black,
            executor=game_master,
            name="execute_move",
            description="Hamle yapmak için bu aracı çağırın.",
        )

        register_function(
            available_moves,
            caller=agent_black,
            executor=game_master,
            name="available_moves",
            description="Geçerli hamleleri alın.",
        )

        agent_white.register_nested_chats(
            trigger=agent_black,
            chat_queue=[
                {
                    "sender": game_master,
                    "recipient": agent_white,
                    "summary_method": "last_msg",
                }
            ],
        )

        agent_black.register_nested_chats(
            trigger=agent_white,
            chat_queue=[
                {
                    "sender": game_master,
                    "recipient": agent_black,
                    "summary_method": "last_msg",
                }
            ],
        )

        st.info("""
Bu satranç oyunu iki AG2 yapay zeka ajanı arasında oynanır:
- **Ajan Beyaz**: Beyaz taşları kontrol eden GPT-4o-mini destekli satranç oyuncusu
- **Ajan Siyah**: Siyah taşları kontrol eden GPT-4o-mini destekli satranç oyuncusu

Oyun, aşağıdakileri yapan bir **Oyun Yöneticisi** tarafından yönetilir:
- Tüm hamleleri doğrular
- Satranç tahtasını günceller
- Oyuncular arası sıra geçişini yönetir
- Geçerli hamle bilgilerini sağlar
""")

        initial_board_svg = chess.svg.board(st.session_state.board, size=300)
        st.subheader("Başlangıç Tahtası")
        st.image(initial_board_svg)

        if st.button("Oyunu Başlat"):
            st.session_state.board.reset()
            st.session_state.made_move = False
            st.session_state.move_history = []
            st.session_state.board_svg = chess.svg.board(st.session_state.board, size=300)
            st.info("Yapay zeka ajanları şimdi birbirlerine karşı oynayacak. Her ajan tahtayı analiz edecek, "
                   "Oyun Yöneticisi'nden (proxy ajan) geçerli hamleleri isteyecek ve stratejik kararlar verecek.")
            st.success("Ajanlar arasındaki etkileşimi terminal çıktısında görebilirsiniz, ajanlar arasındaki hamleler bittikten sonra tüm satranç tahtası hamlelerini aşağıda görebilirsiniz!")
            st.write("Oyun başladı! Beyaz'ın sırası.")

            chat_result = agent_black.initiate_chat(
                recipient=agent_white, 
                message="Hadi satranç oynayalım! İlk sen başla, senin hamlen.",
                max_turns=st.session_state.max_turns,
                summary_method="reflection_with_llm"
            )
            st.markdown(chat_result.summary)

            # Hamle geçmişini göster (her hamle için tahtalar)
            st.subheader("Hamle Geçmişi")
            for i, move_svg in enumerate(st.session_state.move_history):
                # Hangi ajanın hamle yaptığını belirle
                if i % 2 == 0:
                    move_by = "Ajan Beyaz"  # Çift indeksli hamleler Beyaz tarafından
                else:
                    move_by = "Ajan Siyah"  # Tek indeksli hamleler Siyah tarafından
                
                st.write(f"{i + 1}. Hamle - {move_by}")
                st.image(move_svg)

        if st.button("Oyunu Sıfırla"):
            st.session_state.board.reset()
            st.session_state.made_move = False
            st.session_state.move_history = []
            st.session_state.board_svg = None
            st.write("Oyun sıfırlandı! Yeni bir oyun başlatmak için 'Oyunu Başlat' düğmesine tıklayın.")

    except Exception as e:
        st.error(f"Bir hata oluştu: {e}. Lütfen API anahtarınızı kontrol edin ve tekrar deneyin.")

else:
    st.warning("Lütfen oyunu başlatmak için kenar çubuğuna OpenAI API anahtarınızı girin.")