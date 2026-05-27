from modules.reflection import run_full_agent
from modules.voice import speak, speak_async, listen_from_mic  # ← Add listen

def get_user_input(input_mode: str = 'text'):
    """
    Text அல்லது Voice mode-ல் input get செய்யும்
    """
    if input_mode == 'voice':
        print("\n🎤 Voice Mode Activated")
        user_input = listen_from_mic()
        
        if user_input is None:
            print("⚠️  Voice input failed. Try typing instead.\n")
            input_mode = 'text'
            user_input = input("🤔 Ask MiniAGI: ").strip()
        
        return user_input, input_mode
    
    else:
        # Text mode (default)
        user_input = input("🤔 Ask MiniAGI: ").strip()
        return user_input, 'text'


def interactive_mode():
    """
    User-ஐ questions கேட்டு agent-ஐ run செய்யும்
    Voice + Text input support! 🎤📝
    """
    print("\n" + "="*60)
    print("🤖 MiniAGI Interactive Mode — Voice + Text! 🎤📝")
    print("="*60)
    print("\n📝 Instructions:")
    print("   - Type your question (normal mode)")
    print("   - Type 'voice' to use microphone 🎤")
    print("   - Type 'voice off' to disable voice output")
    print("   - Type 'voice on' to enable voice output")
    print("   - Type 'history' to see past questions")
    print("   - Type 'clear' to clear history")
    print("   - Type 'exit' to stop")
    print("\n" + "="*60 + "\n")

    history = []
    voice_output_enabled = True  # Voice output flag
    input_mode = 'text'  # text or voice

    while True:
        try:
            # Get user input (text or voice)
            print(f"\n[Input Mode: {input_mode.upper()}]")
            
            if input_mode == 'voice':
                user_input, input_mode = get_user_input('voice')
            else:
                user_input, input_mode = get_user_input('text')

            if not user_input:
                print("⚠️  Please enter a question!\n")
                continue

            # ===== COMMANDS =====

            # Switch to voice input
            if user_input.lower() == 'voice':
                input_mode = 'voice'
                print("🎤 Switched to Voice Input Mode\n")
                continue

            # Switch to text input
            if user_input.lower() == 'text':
                input_mode = 'text'
                print("📝 Switched to Text Input Mode\n")
                continue

            # Voice output toggle
            if user_input.lower() == 'voice off':
                voice_output_enabled = False
                print("🔇 Voice output disabled\n")
                continue

            if user_input.lower() == 'voice on':
                voice_output_enabled = True
                print("🔊 Voice output enabled\n")
                continue

            # Exit commands
            if user_input.lower() in ['exit', 'quit', 'bye']:
                if voice_output_enabled:
                    speak("Goodbye! Thanks for using MiniAGI")
                print("\n👋 Goodbye!\n")
                break

            # History command
            if user_input.lower() == 'history':
                if history:
                    print("\n📚 Past Questions:")
                    for i, (q, a) in enumerate(history, 1):
                        print(f"\n{i}. Q: {q}")
                        print(f"   A: {a[:100]}...")
                    print()
                else:
                    print("\n📚 No history yet!\n")
                continue

            # Clear command
            if user_input.lower() == 'clear':
                history = []
                print("\n🗑️  History cleared!\n")
                continue

            # ===== ASK MINIAGI =====
            print("\n⏳ MiniAGI is thinking...\n")
            
            try:
                answer = run_full_agent(user_input)
                
                # Save to history
                history.append((user_input, answer))
                
                # Display answer
                print("\n" + "="*60)
                print("✅ MiniAGI's Answer:")
                print("="*60)
                print(f"\n{answer}\n")
                print("="*60 + "\n")

                # 🎤 SPEAK THE ANSWER
                if voice_output_enabled:
                    print("🔊 Speaking answer...\n")
                    speak(answer)
                    print()

            except Exception as e:
                error_msg = f"Error: {str(e)}"
                print(f"\n❌ {error_msg}\n")
                if voice_output_enabled:
                    speak(error_msg)

        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}\n")


if __name__ == "__main__":
    interactive_mode()