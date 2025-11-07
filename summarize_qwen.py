import sys
import torch
import trafilatura
from transformers import AutoModelForCausalLM, AutoTokenizer

# --- Part 1: Web Scraping Function ---

def scrape_article_text(url: str) -> str | None:
    """
    Downloads a webpage and extracts the main article text, removing ads,
    menus, and other boilerplate.
    
    Args:
        url: The URL of the article to scrape.

    Returns:
        The cleaned article text as a string, or None if it fails.
    """
    print(f" Scraping article from: {url}")
    # fetch_url downloads the content of the URL
    downloaded = trafilatura.fetch_url(url)
    
    if downloaded is None:
        print("❌ Error: Failed to download the article content.")
        return None
        
    # extract the main text, ignoring comments and tables for a cleaner summary
    article_text = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
    
    if article_text:
        print("✅ Successfully extracted article text.")
        return article_text
    else:
        print("❌ Error: Could not find main article text on the page.")
        return None

# --- Part 2: Summarization Function ---

def summarize_with_qwen(text: str, model, tokenizer) -> str:
    """
    Generates a summary for the given text using the Qwen3-0.6B model.

    Args:
        text: The article text to summarize.
        model: The pre-loaded transformer model.
        tokenizer: The pre-loaded tokenizer.

    Returns:
        The generated summary as a string.
    """
    print(" Summarizing text with Qwen3-0.6B...")

    # 1. Create a detailed prompt for the summarization task
    prompt = f"""
    Please provide a concise and clear summary of the following article. 
    Focus on the main points, key findings, and conclusions. The summary should be 
    easy to understand for someone who has not read the original text.

    ARTICLE:
    {text}
    """
    
    messages = [{"role": "user", "content": prompt}]

    # 2. Apply the chat template. We set `enable_thinking=False` for direct summarization.
    # This is more efficient than the default reasoning mode for this task.
    text_input = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False 
    )

    # 3. Tokenize the formatted prompt and move it to the correct device (CPU or MPS on Mac)
    model_inputs = tokenizer([text_input], return_tensors="pt").to(model.device)

    # 4. Generate the summary using parameters recommended for non-thinking mode
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=512,  # Limit summary length
        temperature=0.7,
        top_p=0.8,
        top_k=20
    )
    
    # 5. Slice the output to remove the input prompt, leaving only the generated response
    output_ids = generated_ids[0][len(model_inputs.input_ids[0]):]
    
    # 6. Decode the token IDs back into a readable string
    summary = tokenizer.decode(output_ids, skip_special_tokens=True).strip()
    
    print("✅ Summary generated successfully.")
    return summary


# --- Main Execution Block ---

if __name__ == "__main__":
    # Check if a URL was provided as a command-line argument
    if len(sys.argv) < 2:
        print("Usage: python summarize_qwen.py <URL_OF_ARTICLE>")
        sys.exit(1)
        
    article_url = sys.argv[1]

    # --- Load Model and Tokenizer ---
    print("Setting up the Qwen3-0.6B model...")
    print("Note: The first run will download the model (~1.2 GB). Please be patient.")

    model_name = "Qwen/Qwen3-0.6B"
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype="auto",  # Automatically selects precision (e.g., float16)
            device_map="auto"    # Automatically uses MPS (Mac GPU) if available
        )
    except Exception as e:
        print(f"❌ Failed to load the model. Error: {e}")
        print("Please ensure you have a stable internet connection and sufficient disk space.")
        sys.exit(1)

    # Inform the user which device is being used
    device = next(model.parameters()).device
    print(f"✅ Model loaded successfully on device: {str(device).upper()}")
    if "mps" in str(device):
        print("   (Running on Apple Silicon GPU)")

    # --- Run the Process ---
    # Step 1: Scrape the article
    article_content = scrape_article_text(article_url)
    
    if article_content:
        # Step 2: Summarize the content
        final_summary = summarize_with_qwen(article_content, model, tokenizer)
        
        # Step 3: Print the final result
        print("\n" + "="*50)
        print("✨ Article Summary ✨")
        print("="*50)
        print(final_summary)
        print("="*50 + "\n")
