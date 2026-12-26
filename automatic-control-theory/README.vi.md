# Lý thuyết điều khiển tự động

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

[Mở phòng thực hành](https://kimphuctran.github.io/book-labs/automatic-control-theory/?lang=vi) · [Mô phỏng ổn định](https://kimphuctran.github.io/book-labs/automatic-control-theory/stability.html?lang=vi) · [Tải bộ thực hành](https://kimphuctran.github.io/book-labs/automatic-control-theory/Python_Labs.zip)

Dự đoán kết quả, chạy thí nghiệm rồi thay đổi một giả thiết. Trong báo cáo, phân biệt chứng minh, kiểm tra bằng số và quan sát thực nghiệm.

## Thí nghiệm với Python

Dùng Python 3.12. Giải nén và mở cửa sổ dòng lệnh trong thư mục chứa tệp requirements.txt. Tạo và kích hoạt môi trường ảo rồi chạy các lệnh sau.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Mỗi chương trình lưu một hình PDF trong thư mục figures. Để mở notebook, dùng hai lệnh cuối để cài và chạy JupyterLab trong cùng môi trường. Các bài dùng dữ liệu mô phỏng và không kết nối với cơ cấu chấp hành thực.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | Câu hỏi | Mã nguồn | Notebook |
|---|---|---|---|
| 01 | **Điều khiển nhiệt độ** · Khi công suất nhiệt thất thoát tăng thêm 4 W, nhiệt độ cân bằng của từng phương án thay đổi bao nhiêu? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | **Các đường truyền trong vòng kín** · Tín hiệu thử nào giúp phát hiện việc đảo dấu nhiễu đo trong phương trình đầu ra? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | **Điểm không và độ quá điều chỉnh** · Chuyển điểm không từ −4 sang +4 làm thay đổi chuyển động ban đầu như thế nào? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | **Quỹ đạo nghiệm số** · Có bao nhiêu cực đi sang nửa mặt phẳng phải khi K tăng từ 5,9 lên 6,1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | **Nyquist và thời gian trễ** · Độ trễ bao nhiêu sẽ làm hết dự trữ pha tại tần số cắt biên độ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | **Tích lũy quá mức ở khâu tích phân** · Vì sao bộ PI thông thường vẫn yêu cầu công suất tối đa sau khi giảm giá trị đặt ở giây thứ 12? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | **Đặt cực** · Độ lớn cực đại của lực thay đổi thế nào khi chuyển các cực từ −3 và −2 sang −6 và −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | **Lấy mẫu và ổn định** · Vì sao bàn trượt có đáp ứng khác nhau khi chu kỳ lấy mẫu là 0,35 s và 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | **Ước lượng vận tốc** · Bộ lọc Kalman giảm RMSE của ước lượng vận tốc bao nhiêu so với phương pháp sai phân lùi? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | **Phân tích Lyapunov cục bộ** · Với bán kính 1,5, từ ma trận P có thể suy ra cận nào cho tốc độ suy giảm của hàm Lyapunov? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | **Phản hồi tối ưu** · Chi phí nhỏ nhất trên lưới hệ số phản hồi chênh lệch bao nhiêu so với nghiệm Riccati? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | **Điều khiển dự báo có ràng buộc** · Từ trạng thái ban đầu 3, vì sao cả bốn tín hiệu điều khiển trong phương án tối ưu đầu tiên đều bằng −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | **Điều khiển nhiệt độ bằng bộ điều khiển số** · Với chu kỳ lấy mẫu 1 s, hệ số khuếch đại nào đưa cực của hệ rời rạc đến −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | **Lưới tần số** · Độ trễ 0,45 s có vượt ngưỡng trễ tới hạn đầu tiên tính từ dự trữ pha không? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | **MPC với CVXPY** · Vì sao bài toán dự báo bốn bước có nghiệm khả thi khi xuất phát từ 3 nhưng vô nghiệm khi xuất phát từ 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | **Nhận dạng hệ thống** · Tăng biên độ kích thích từ 0 lên 0,3 ảnh hưởng thế nào đến hạng của ma trận dữ liệu và sai số trên tập kiểm định? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | **Phản hồi bằng mạng nơ-ron** · Cực của hệ tuyến tính hóa thay đổi thế nào khi chặn hằng số Lipschitz của số hạng hiệu chỉnh ở mức 0,35? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | **Lặp chính sách** · Từ hệ số ban đầu 0,3, sau sáu lần cập nhật, hệ số học được chênh lệch bao nhiêu so với hệ số LQR? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | **Hệ chuyển mạch** · Bán kính phổ của tích ma trận qua hai bước thay đổi thế nào khi phần tử ngoài đường chéo tăng từ 0,4 lên 0,8? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | **Lọc tín hiệu điều khiển** · Khi độ lớn nhiễu không vượt quá 0,08, hệ số co 0,8 ảnh hưởng thế nào đến độ lớn của trạng thái cuối? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | **Ma sát tại khớp robot** · Vì sao năng lượng của khớp tăng khi bù ma sát theo mô hình đã học mà không giới hạn hệ số bù? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | **Điều độ sản xuất** · Chuẩn của sai số thay đổi thế nào khi mỗi chế độ điều độ được duy trì trong ba chu kỳ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | **Bám quỹ đạo xe** · Khi xe đi được 3 m mỗi chu kỳ lấy mẫu, ảnh trễ một chu kỳ làm thay đổi bán kính phổ như thế nào? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | **Cân bằng của robot hình người** · Với tầm bước tối đa 0,30 m, vì sao độ lệch ban đầu 0,20 m và 0,21 m dẫn đến hai kết quả khác nhau? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | **Bổ sung hàng trong chuỗi cung ứng** · Phương sai lượng đặt hàng thay đổi thế nào khi dùng dự báo từ mô hình đã khớp thay cho dự báo bằng không? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
