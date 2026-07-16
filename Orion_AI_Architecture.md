# Orion - Personal AI Agent Architecture

> Phiên bản này được cập nhật để phản ánh mục tiêu thực tế: xây dựng một persona AI Agent cá nhân, có thể hỗ trợ các tác vụ hàng ngày như trao đổi thông tin, tóm tắt nội dung, đọc và trả lời email, thêm lịch, ghi nhớ sở thích và ngữ cảnh người dùng.

## 1. Tầm nhìn của dự án

Orion là một hệ thống AI Agent cá nhân, hoạt động như một trợ lý số cho người dùng. Nó không chỉ là một chatbot thông thường, mà là một "AI operating system" có thể:

- trao đổi thông tin theo ngữ cảnh riêng của người dùng
- tóm tắt email, tài liệu, ghi chú hoặc nội dung dài
- đọc và đề xuất phản hồi email
- tạo, cập nhật và quản lý lịch trình
- ghi nhớ sở thích, thói quen và thông tin quan trọng của người dùng
- mở rộng thành các tác vụ tự động hóa trong tương lai như nghiên cứu web, quản lý file, theo dõi công việc, tổng hợp báo cáo hàng ngày

Mục tiêu chính là xây dựng một hệ thống có thể dùng lâu dài, dễ mở rộng và không phụ thuộc quá nhiều vào một provider LLM duy nhất.

---

## 2. Nguyên tắc thiết kế

1. Brain là trung tâm
   - Tất cả quyết định hành động đều đi qua Brain.

2. LLM chỉ là engine sinh ngôn ngữ
   - Không đặt LLM ở trung tâm hệ thống.

3. Tool là plugin
   - Mỗi công cụ như Gmail, Calendar, Browser, Filesystem đều là một module riêng và có thể thay thế hoặc mở rộng.

4. Memory là tài sản cốt lõi
   - Hệ thống phải ghi nhớ sở thích, ngữ cảnh, lịch sử tương tác và các sự kiện quan trọng.

5. Mọi interface đều có thể thay đổi
   - CLI, web, voice hoặc mobile đều có thể được thêm vào mà không làm thay đổi toàn bộ logic nghiệp vụ.

6. Mọi agent đều dùng chung tool và memory
   - Không cho agent tự viết logic riêng nếu có thể dùng lại tool chung.

---

## 3. Kiến trúc tổng thể

```text
User
  ↓
Interface (CLI / Web / Voice)
  ↓
Brain
  ↓
Planner
  ↓
Router
  ├── LLM response
  └── Tool execution
        ↓
   Memory Update
        ↓
   Response to User
```

Luồng làm việc cơ bản:

- Người dùng gửi yêu cầu qua interface.
- Brain phân tích intent và quyết định cần dùng tool hay chỉ cần phản hồi bằng LLM.
- Nếu cần thao tác bên ngoài, router chọn tool phù hợp.
- Kết quả được lưu vào memory.
- Brain trả về phản hồi cuối cùng cho người dùng.

---

## 4. Cấu trúc thư mục đề xuất

```text
orion/
│
├── main.py                    # Entry point
├── config.py                  # Cấu hình chung
├── requirements.txt           # Dependency
│
├── core/                      # Trái tim hệ thống
│   ├── brain.py               # Điều phối luồng chính
│   ├── session.py             # Quản lý phiên hội thoại
│   ├── message.py             # Model tin nhắn
│   ├── planner.py             # Lập kế hoạch hành động
│   ├── router.py              # Chọn tool / agent phù hợp
│   ├── persona.py             # Persona engine
│   └── events.py              # Event bus
│
├── providers/                 # Kết nối LLM
│   ├── base.py                # Interface chung cho provider
│   ├── openai.py
│   ├── ollama.py
│   └── llamacpp.py
│
├── memory/                    # Memory hệ thống
│   ├── manager.py             # Cổng truy cập memory duy nhất
│   ├── working.py             # Context hội thoại hiện tại
│   ├── profile.py             # Thông tin người dùng
│   ├── semantic.py            # Fact / knowledge lâu dài
│   ├── episodic.py            # Sự kiện và lịch sử
│   └── vector_store.py       # Vector DB nếu cần
│
├── tools/                     # Các công cụ bên ngoài
│   ├── base.py                # BaseTool
│   ├── registry.py            # Quản lý tool registry
│   ├── gmail/
│   ├── calendar/
│   ├── browser/
│   ├── filesystem/
│   ├── weather/
│   ├── youtube/
│   └── github/
│
├── agents/                    # Agent phối hợp nhiều tool
│   ├── email_agent.py
│   ├── research_agent.py
│   ├── planner_agent.py
│   └── coding_agent.py
│
├── workflows/                 # Workflow cố định
│   ├── morning_briefing.py
│   ├── inbox_zero.py
│   └── meeting_assistant.py
│
├── prompts/                   # Prompt template
│   ├── persona.md
│   ├── planner.md
│   ├── email.md
│   ├── summarize.md
│   └── coding.md
│
├── interfaces/                # Input / output adapters
│   ├── cli.py
│   ├── web.py
│   └── voice.py
│
├── storage/                   # Storage backend
│   ├── sqlite.py
│   ├── chroma.py
│   └── redis.py
│
├── shared/                    # Utility chung
│   ├── logger.py
│   ├── constants.py
│   └── utils.py
│
├── docs/
├── tests/
└── README.md
```

---

## 5. Vai trò từng module

### core/

Module này là trung tâm điều phối. Nó không cần biết Gmail, SQLite hay Ollama. Nó chỉ làm việc với interface trừu tượng:

- LLMProvider
- MemoryManager
- ToolRegistry

Nhiệm vụ chính:

- nhận user input
- phân tích intent
- gọi planner
- lựa chọn tool hoặc LLM
- tạo response cuối cùng

### providers/

Đây là nơi kết nối với các mô hình ngôn ngữ như OpenAI, Ollama hoặc local LLM. Mỗi provider phải implement cùng một interface chung.

### memory/

Memory là phần làm cho Orion khác biệt so với một chatbot thuần túy. Nó lưu:

- profile: thông tin cá nhân, sở thích, phong cách giao tiếp
- working: ngữ cảnh trò chuyện hiện tại
- semantic: kiến thức lâu dài và facts
- episodic: lịch sử sự kiện, email, meeting, reminder

### tools/

Mỗi tool chỉ đảm nhận một trách nhiệm rõ ràng. Ví dụ:

- CalendarTool: create_event, list_events, update_event
- GmailTool: read_inbox, draft_reply, send_email
- BrowserTool: search_web, summarize_page
- FilesystemTool: read_file, write_note, search_documents
- WeatherTool: get_forecast
- YoutubeTool: summarize_video

### agents/

Agent là tầng cao hơn tool. Nó phối hợp nhiều tool để thực hiện một task phức tạp.

Ví dụ:

- EmailAgent: đọc inbox -> tóm tắt -> đề xuất phản hồi -> chờ xác nhận
- ResearchAgent: search -> summarize -> save memory
- PlannerAgent: phân tích công việc và sắp xếp thứ tự ưu tiên

### workflows/

Workflow là các chuỗi tác vụ lặp lại hàng ngày.

Ví dụ:

- Morning Briefing: xem lịch, thời tiết, email mới, tóm tắt ngắn
- Inbox Zero: đọc và phân loại email
- Meeting Assistant: chuẩn bị nội dung, note, recap sau cuộc họp

### interfaces/

Các interface nhận input và trả output. Chúng không chứa logic nghiệp vụ; chỉ đóng vai trò kết nối với người dùng.

---

## 6. Persona của Orion

Persona là phần quyết định cách AI "trả lời" và "hành động". Một persona tốt cho AI trợ lý cá nhân nên có các đặc điểm sau:

- thân thiện, lịch sự và tự nhiên
- ngắn gọn nhưng đủ chi tiết khi cần
- có khả năng hỏi lại nếu yêu cầu mơ hồ
- ưu tiên hành động hơn là chỉ nói chuyện khi có thể thực hiện tác vụ
- luôn tôn trọng quyền riêng tư và không tự ý thao tác dữ liệu nhạy cảm
- ghi nhớ sở thích và phong cách giao tiếp của người dùng

Một ví dụ về persona:

> "Tôi là Orion, trợ lý cá nhân của bạn. Tôi có thể giúp bạn trao đổi thông tin, tóm tắt nội dung, xử lý email và quản lý lịch trình. Khi cần, tôi sẽ hỏi lại để làm rõ yêu cầu trước khi hành động."

---

## 7. MVP đầu tiên nên triển khai

Để bắt đầu đúng hướng, nên ưu tiên xây dựng các chức năng cốt lõi trước:

1. Chat cơ bản với memory ngắn hạn
2. Lưu profile người dùng và sở thích
3. Tóm tắt nội dung đầu vào
4. Đọc và đề xuất phản hồi email
5. Tạo sự kiện trên lịch
6. Workflow Morning Briefing

Sau đó mới mở rộng sang:

- browser research
- file system automation
- web interface
- voice assistant
- auto-reminder và task scheduling

---

## 8. Các luồng sử dụng chính

### Luồng 1: Trao đổi thông tin

User -> Chat -> Brain -> LLM -> Response

### Luồng 2: Tóm tắt nội dung

User gửi email / tài liệu / ghi chú -> Summarizer -> Response summary

### Luồng 3: Quản lý email

User yêu cầu "đọc email mới" -> GmailTool -> summarize -> draft / suggest reply

### Luồng 4: Quản lý lịch

User yêu cầu "thêm một cuộc họp vào thứ 4 lúc 14:00" -> CalendarTool -> create event

### Luồng 5: Morning briefing

System tự động tổng hợp thông tin từ lịch, thời tiết, email mới và gửi bản tóm tắt mỗi sáng

---

## 9. Kết luận

Orion không nên được nhìn như một chatbot đơn thuần. Nó là một hệ thống trợ lý cá nhân có thể học được ngữ cảnh, nhớ được sở thích và thực hiện các tác vụ hàng ngày. Điều quan trọng là giữ kiến trúc phân lớp, rõ ràng và dễ mở rộng để bạn có thể phát triển từ MVP ban đầu thành một AI agent thật sự hữu ích trong đời sống hàng ngày.
