import streamlit as st
import streamlit.components.v1 as components

# Cấu hình trang
st.set_page_config(page_title="Gửi người bạn dễ thương của tớ", page_icon="❤️")

# Nội dung HTML & CSS (Copy phong cách từ video)
html_code = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&display=swap');
    
    body {
        background-color: #fff5f7;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        margin: 0;
    }

    .container {
        text-align: center;
        cursor: pointer;
    }

    /* Hiệu ứng trái tim đập */
    .heart {
        width: 120px;
        fill: #ff4d6d;
        filter: drop-shadow(0 0 10px rgba(255, 77, 109, 0.5));
        animation: heartBeat 1.2s infinite;
        transition: transform 0.3s;
    }

    @keyframes heartBeat {
        0% { transform: scale(1); }
        15% { transform: scale(1.25); }
        30% { transform: scale(1); }
        45% { transform: scale(1.4); }
        100% { transform: scale(1); }
    }

    /* Bức thư */
    .letter {
        display: none;
        width: 90%;            /* Chiều rộng chiếm 90% khung hình */
        max-width: 600px;      /* Nhưng không vượt quá 600px để tránh quá bè */
        background: white;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 15px 35px rgba(255, 77, 109, 0.2);
        margin: 20px auto;     /* Căn giữa khung thư */
        border: 2px solid #ffccd5;
        font-family: 'Arial', sans-serif;
        animation: slideIn 0.8s ease-out;
        max-height: 500px;     
        overflow-y: auto;      
    }

    @keyframes slideIn {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .letter h2 {
        color: #ff4d6d;
        font-family: 'Dancing Script', cursive;
        font-size: 2em;
    }

    .letter p {
        color: #555;
        line-height: 1.6;
        font-size: 15px;
    }

    .instruction {
        color: #ff8fa3;
        font-weight: bold;
        margin-bottom: 10px;
        font-family: sans-serif;
    }
</style>

<div class="container" onclick="showLetter()">
    <div id="hint" class="instruction">Chạm vào trái tim đi...</div>
    <svg class="heart" viewBox="0 0 32 32">
        <path d="M16 28.5L14.1 26.7C7.3 20.6 2 15.7 2 9.9 2 5.1 5.8 1.3 10.6 1.3c2.7 0 5.3 1.3 7 3.3 1.7-2 4.3-3.3 7-3.3 4.8 0 8.6 3.8 8.6 8.6 0 5.8-5.3 10.7-12.1 16.8L16 28.5z"/>
    </svg>

    <div id="letter" class="letter">
        <h2>Cho Hiếu chào cậu nhá,</h2>
        <p> Hmmm tớ cũng không biết nên bắt đầu thư từ đâu chắc đầu tiên cho tớ gửi lại cậu 1 lời xin lỗi chân thành vì đôi lần làm cậu khóc
        và tớ cảm thấy rất áy náy khi gần kết thúc năm 2025 rồi mà còn khiến cậu tổn thương. Thật sự thì tớ cảm thấy 2 đứa mình đang trong 
        1 giai đoạn rất khó khăn nhỉ, kiểu bắt đầu có xích mích nè rồi bất đồng quan điểm hiểu lầm nhau nghe cứ như mấy đứa yêu nhau được mấy năm 
        rồi ấy:)))), nhưng mà thật sự tớ viết bức thư này là 1 lời xin lỗi cũng như là hi vọng cậu có thể tha thứ cho tớ để cả 2 cùng bước tiếp.
        Chắc cậu cũng thấy lạ lắm tại sao mang tiếng viết thư mà nó online thế này:))) thì thật sự là tớ đã có 1 bản viết tay rồi mà tớ cũng muốn tìm 
        món quà gì đó tặng cậu rồi kèm bức thư luôn như cái cách ngày xưa cậu làm vậy với tớ á. Ban đầu tớ có lên kế hoạch là gấu bông mà thấy bữa
        cậu được tặng 1 con cũng to to rồi nên thôi:))). Tớ đắn đo cũng nhiều món lắm mà chắc cậu cũng hiểu là dạo này tớ cũng hơi khó khăn không thể
        tặng trang sức hay đồ makeup được mà thấy cậu cũng chẳng thiếu thốn gì độc lập giỏi giang quá nên thôi tớ muốn chứng minh tình cảm của tớ bằng
        sự nổ lực nha tại tớ. Tớ rất cố gắng để có thể ngỏ lời yêu với cậu mà không ngờ dạo này nhiều chuyện quá, một chút thanh minh là tớ vẫn rất thương cậu
        không có chán nản hay lừa dối gì đâu. Mọi chuyện vừa qua thì tớ day dứt lắm có thể những lời này hiện tại chẳng còn khiến cậu tin tưởng nữa rồi 
        nhưng tớ vẫn muốn nói lại, vẫn muốn khẳng định là tớ thương cậu nhiều lắm. Cậu thấy đấy thằng này chả giỏi giang gì, vụng về trong tình cảm nên
        tớ rất muốn lấy nổ lực theo đuổi cậu để chứng minh tình cảm của tớ dành cho cậu. Tớ cũng năm nhất thôi á nên code ra cái này cũng vất vả lắm nhưng
        nó chứa đựng rất nhiều thứ tớ muốn dành cho cậu. Mà mình thấy là dạo này sự cố gắng của mình hơi làm phiền cậu do cách mình làm nó thái quá với
        thú thật là mình tiêu cực và áp lực rất nhiều lỡ ảnh hưởng tới cô bé tài chính ngân hàng. Biết cậu suy nghĩ nhiều mà tớ vẫn làm cậu tổn thương
        nên tớ áy náy lắm. Về việc cậu hỏi sao tớ cứ theo đuổi cậu hoài mà không biết mệt hả thì câu trả lời chắc giống cậu những ngày đầu nói chuyện với 
        tớ á. Một cô gái đáng yêu gạ gẫm mình, bất chấp đường xa mang hoa tới tặng mình thì cái cảm xúc bất chấp mọi thứ để theo đuổi cậu có lẽ giống cái 
        cảm xúc cậu dành cho tớ vào những ngày đó vậy. Càng tìm hiểu nhau lâu thì 2 đứa chắc cũng thấy cái hay cái tốt của nhau nhiều rồi nên dạo này bất 
        ổn quá:))). Nhưng tớ muốn nói lại với cậu 1 điều là dù cậu có thế nào tớ vẫn sẽ kiên nhẫn ở lại với cậu, dù hiện tại cậu đã mất niềm tin với tớ thì 
        tớ cũng sẽ sẵn sàng xây nó lại từ đầu lí do thì chắc tớ cũng nói nhiều rồi. Dạo này cậu hờ hững với tớ quá nên tớ sợ mới viết bức thư online này hi vọng
        khôi phục được 1 phần nhỏ nào niềm tin của cậu thôi không cần nhiều đâu, nhiêu đó là tớ yên tâm rồi. Đây là lần đầu tớ viết thư cho 1 người nên văn chương
        hơi ngu ngu có khó hiểu chỗ nào thì hỏi lại tớ nha:))). Lời cuối cùng tớ rất cảm ơn và trân trọng cậu vì đã xuất hiện vào tuổi 18 đầy sống gió của tớ,
        cảm ơn vì cậu đã ở bên tớ thời gian qua, hi vọng những lời tớ viết sẽ phần nào giúp cả 2 cùng vượt qua giai đoạn khó khăn này nhé vì 1 ngày nào đó trong năm
        sau tớ muốn tỏ tình cậu để đường đường chính chính nói lời yêu cậu cho cả thế giới biết 🫶 <p>
    </div>
</div>

<script>
    function showLetter() {
        document.getElementById('letter').style.display = 'block';
        document.getElementById('hint').style.display = 'none';
    }
</script>
"""

# Hiển thị vào Streamlit
components.html(html_code, height=1200)