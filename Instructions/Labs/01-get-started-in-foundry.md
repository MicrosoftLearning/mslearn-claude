---
lab:
  title: Use Claude in Microsoft Foundry
  description: Use an Anthropic Claude model in Microsoft Foundry to create an AI agent.
  level: 200
  duration: 40 minutes
  islab: true
---

# Use Claude in Microsoft Foundry

![Image of Anton.](./Media/anton-icon.png)<br/>**Hi, I'm Anton.**<br/>I'll be here to help you with hints and tips as you work through this lab; in which you'll use Microsoft Foundry to develop an AI agent based on an Anthropic *Claude* model.

This exercise should take approximately **40** minutes to complete.

> **Note**: Many components of Microsoft Foundry, including the Microsoft Foundry portal, are subject to continual development. This reflects the fast-moving nature of artificial intelligence technology. Some elements of your user experience may differ from the images and descriptions in this exercise!

## Before you start

Set up your environment for the lab by following the [setup instructions](./00-setup.md).

## Deploy and test a *Claude* model in the Microsoft Foundry portal

Microsoft Foundry uses *projects* to organize models, resources, data, and other assets used to develop an AI solution.

1. In a web browser, open the [Microsoft Foundry portal](https://ai.azure.com){:target="_blank"} at `https://ai.azure.com` and sign in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in, and if necessary use the **Foundry** logo at the top left to navigate to the home page.
1. If you do not have any existing projects, you may be prompted to create one. If so, do so with a suitable project name.

    Alternatively, create a new project with a unique name; expanding the  **Advanced options** area to specify the following settings for your project:
    - **Foundry resource**: *Enter a valid name for your AI Foundry resource.*
    - **Subscription**: *Your Azure subscription*
    - **Resource group**: *Create or select a resource group*
    - **Region**: Select any of the **AI Foundry recommended** regions in [this list](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#supported-regions){:target="_blank"}

    > ![Image of Anton.](./Media/anton-icon.png)<br/>**Tip**: Depending on your permissions in the Azure subscription, you may need to clear the option to set up recommended resources.

1. Wait for your project to be created, and close any welcome dialogs that are displayed. It may take a few minutes. After creating or selecting a project in the new Foundry portal, it should open in a page similar to the following image:

    ![Screenshot of the Foundry project home page.](./Media/foundry-portal-home.png)

### Find and deploy a *Claude* model

At the heart of every AI agent, there's a large language model (LLM). The Foundry models catalog includes models from a wide range of providers, including Anthropic; the AI lab behind *Claude*.

1. Now you're ready to explore models. In the Navigation pane, select the **Catalog** page.

    Microsoft Foundry provides a large catalog of models, services, tools, and other assets that you can use in your AI apps and agents.

1. Select the **Models** tab, and apply the following filters:
    - **Availability**: Available in my project.
    - **Publisher**: Anthropic

    ![Screenshot of the AI Foundry model catalog.](./Media/anthropic-models.png)

    > ![Image of Anton.](./Media/anton-icon.png)<br/>**Tip**: If there are no models from Anthropic available in your project, it could be beause you're using a subscription in which paying for Anthropic models through the marketplace is not supported (such as a free trial) or because your project was created in a region in which Anthropic models are not avaialable (in which case, create a new project in a supported region)<br><br>See [Deploy and use Claude models in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-claude){:target="_blank"} for information about subscription prerequisites and supported regions.

1. Select a Claude *Haiku* model that is hosted on Azure to view its details.

    ![Screenshot of the Claude Haiku 5.5 model page.](./Media/haiku-model.png)

    > ![Image of Anton.](./Media/anton-icon.png)<br/>**Tip**: You can compare models in the Foundry Portal to find the one with optimal metrics for your use case. In this exercise, Claude Haiku will provide sufficient functionality and performance at the lowest cost.

1. Use the **Deploy** button to deploy the model using the default settings. Deployment may take a minute or so. If deployment with the default settings fails, you can try using custom settings.

    When prompted for an industry, select an appropriate industry for your organization.

1. When the model has been deployed, view the model playground page that is opened. It may take a further minute or so to prepare the model for chatting.

    ![Screenshot of the model playground.](./Media/chat-playground.png)

### Chat with the model

You can use the playground to explore the model by chatting with it.

1. Use the button at the bottom of the left navigation pane to hide it and give yourself more room to work with.
1. In the **Chat** pane, enter a prompt such as `Who was Ada Lovelace?`, and review the response.

    ![Screenshot of the chat pane with a response.](./Media/chat-response.png)

1. Enter a follow-up prompt, such as `Tell me more about her work with Charles Babbage.` and review the response.

    Generative AI chat applications often include the conversation history in the prompt; so the context of the conversation is retained between messages. In this case, "her" is interpreted as referring to Ada Lovelace.

1. At the top-right of the chat pane, use the **New chat** button to restart the conversation. This removes all conversation history.
1. Enter a new prompt, such as `Tell me about the ELIZA chatbot.` and view the response.
1. Continue the conversation with prompts such as `How does it compare with modern LLMs?`.

### Specify instructions in a *system prompt*

To support specific use cases, you should use a *system prompt* to provide the model with instructions that guide its responses. You can use the system prompt to give the model a specific focus or role, and provide guidelines about format, style, and constraints about what the model should and should not include in its responses.

1. In the model playground, at the top-right of the chat pane, use the **New chat** button to restart the conversation and remove the conversation history.
1. In the pane on the left, in the **Instructions** text area, change the system prompt to:

    ```
   You are an expert in the history of computing and AI. You only answer questions about significant people and events in the development of computing, and about notable vintage computers. Do not engage in conversations on any topic that is unrelated to computing history.
    ```

1. Now enter a new user prompt related to computing history, such as `What was Alan Turing's contribution to the development of AI?`

    Review the response, which should provide some history of computing information.

1. Try asking an "off-topic" question, such as `Give me a recipe for pancakes`; and view the response. 

## Use the model in a client application

So far you've successfully deployed and tested a Claude model in Microsoft Foundry. To take it into production, you need to write code that consumes it from its endpoint in your Foundry Azure resource.

1. In the playground page in the Foundry portal, use the **</> Continue in code** button to view sample Python code to use the Claude Haiku model in your project. Select **Entra ID authentication**.

    > ![Image of Anton.](./Media/anton-icon.png)<br/>**Tip**: You can choose between *Entra ID authentication* (which uses a user identity with access to the Foundry resource in Azure) and *Key authentication* (which uses an API key). Using an API key is simpler to configure for testing, but in a production scenario, Entra ID authentication based on a managed identity for the client application is recommended.

1. Note the `endpoint` and `deployment_name` variables in the code, which a client application uses to connect to your deployed Claude model. You'll need these later!

### Configure a client application in Visual Studio Code

A partially completed Flask client application has been provided. You'll complete it to call your deployed Claude model. You will only edit **agent_client.py** and **.env**; the web UI, image upload handling, and dependencies are already provided.

1. In Visual Studio Code, open the command palette (*Ctrl+Shift+P* or on the **View** menu, select **Command Palette**) and enter the `Git:clone` command to clone the `https://github.com/MicrosoftLearning/mslearn-claude` repo to a local folder (it doesn't matter which one).
1. After the clone operation is complete, open the folder in a new instance of Visual Studio when prompted.

    The folder may open in **Restricted mode**. If so, select the mode and trust the authors to allow full functionality..

1. In the **Command Palette**, use the command `python:select interpreter` to create a new **Venv** environment based on your Python 3.1x installation.

    You can choose to install the workspace dependencies in the *requirements.txt* file as you create the environment. Don't worry if you accidentally skip this though; we'll do it in a later step anyway.

1. Wait for the environment to be created. It may take a while, and some notifications may be displayed during the process.
1. In the Activity bar, switch back to the **Explorer** pane, and navigate to the folder containing the application code files at **/computer-history-client**. The application files include:
    - **.env** (the application configuration file)
    - **agent_client.py** (the Python code to interact with your Claude model)
    - **app.py** (the main code file for a Python Flask-based web application)
    - **requirements.txt** (the Python package dependencies that need to be installed)
1. In the **Explorer** pane, right-click the **agent_client.py** file, and select **Open in integrated terminal**.
1. Ensure that the terminal is open in the **/computer-history-client** folder with the prefix **(.venv)** to indicate that the Python environment you created is active.
1. Install the required Python packages by running the following command:

    ```
   pip install -r requirements.txt
    ```

1. In the **Explorer** pane, in the **/computer-history-client** folder, select the **.env** file to open it. Update **ANTHROPIC_ENDPOINT** with the `endpoint` value from the sample code, and **MODEL_DEPLOYMENT_NAME** with its `deployment_name` value. For example:

    ```dotenv
    ANTHROPIC_ENDPOINT=https://your-resource-name.services.ai.azure.com/anthropic
    MODEL_DEPLOYMENT_NAME=claude-haiku-5-5
    ```

    Use the resource's base URL ending in **/anthropic**, not a project endpoint, agent endpoint, or URL ending in **/v1/messages**. Use your actual deployment name, which may differ from the model name. No API key is needed.

1. Save the updated **.env** file.

### Add code to interact with your Claude model

Now you're ready to implement the code that will submit prompts to Claude using the Anthropic Messages API.

1. In the **Explorer** pane, in the **/computer-history-client** folder, select the **agent_client.py** file (<u>not</u> *app.py*) to open it.
1. Review the existing code. You will complete three marked sections using the same approach as the console sample. In the two sections containing a **raise NotImplementedError(...)** placeholder, replace that line with the code provided below.

    > ![Image of Anton.](./Media/anton-icon.png)<br/>**Tip**: As you add code to the code file, be sure to maintain the correct indentation.

1. Find the comment **Import Azure Identity and Anthropic client libraries**, and add the following code to import the Azure Identity classes required to use Entra ID authentication, and the Anthropic Foundry client.

    ```python
   # Import Azure Identity and Anthropic client libraries
   from azure.identity import DefaultAzureCredential, get_bearer_token_provider
   from anthropic import AnthropicFoundry
    ```

1. In the **AgentClient** class, in the **__init__** function, note that code has been provided to load the endpoint and deployment name from the environment configuration file, and to set computing-history instructions. Find the comment **Create Anthropic client authenticated with Azure credentials** and replace the `raise NotImplementedError(...)` placeholder with:

    ```python
   # Create Anthropic client authenticated with Azure credentials
   token_provider = get_bearer_token_provider(
        DefaultAzureCredential(),
        "https://ai.azure.com/.default"
   )
   self.client = AnthropicFoundry(
        azure_ad_token_provider=token_provider,
        base_url=self.endpoint
   )
    ```

1. In the **send_message** function, note that code to prepare the user's prompt, including an optional image, has been provided. In the **try** block, find the comment **Send prompt with full conversation history and get response** and replace the `raise NotImplementedError(...)` placeholder with:

    ```python
   # Send prompt with full conversation history and get response
   response = self.client.messages.create(
        model=self.deployment_name,
        system=self.system_prompt,
        messages=self.conversation_history + [user_entry],
        max_tokens=1024
   )
   assistant_message = "\n".join(
        block.text for block in response.content if block.type == "text"
   )
    ```

1. Read through the rest of the code. Successful user/assistant exchanges are retained in a history of up to ten exchanges. The current prompt is included in the request before it is committed to history, so a failed request does not leave an unanswered user message. The system prompt is supplied separately on each request, and text content blocks are combined for display in the web UI.
1. Save the updated **agent_client.py** file.

### Run the client application

Now you're ready to test the app with your Claude model.

1. In the terminal, use the following command to sign into Azure.

    ```powershell
   az login
    ```

1. When prompted, follow the instructions to sign into Azure. Then complete the sign in process in the command line, viewing (and confirming if necessary) the details of the subscription containing your Foundry resource.
1. After you have signed in, enter the following command to run the application:

    > **Note**: Your signed-in identity needs permission to call the model, such as the **Cognitive Services User** role on the Foundry resource. If a request fails with an authorization error, ask your Azure administrator to grant the required access. The app uses `DefaultAzureCredential` to obtain an Entra ID token; it does not use an API key.

    ```powershell
   python app.py
    ```

1. When the Flask application starts, open your browser and navigate to the URL where it is running - for example, [http://127.0.0.1:5000](http://127.0.0.1:5000) (`http://127.0.0.1:5000`).

    The application web site should look like this:

    ![Screenshot of the computing history agent.](./Media/client-app.png)

1. Enter a prompt, such as `What was ENIAC?` and view the response.
1. Follow up with a second prompt, such as `How does it compare with COLOSSUS?`
1. Try more prompts, like `What made the BBC Micro significant in computing history?`

    Claude should use its knowledge and the computing-history system prompt to provide useful information.

1. The app already includes image upload support; no additional code is needed. Use the image attachment button to upload a PNG or JPEG image of a vintage computer from the *test-images* folder in the repo, and enter a prompt such as `What can you tell me about this computer?`. Review the response, which should provide information about the computer in the image. The app converts the image to an Anthropic image content block.

    ![Screenshot of the computing history app with a response to an image-based prompt.](./Media/computing-history-response2.png)

1. Try another image with a prompt such as `What about this?` or `Tell me about this.`
1. Use the reset button to start a new conversation, then ask an off-topic question such as `Give me a recipe for chocolate cake` to test the system instructions.

1. When you've finished testing the app, close the browser, and in Visual Studio, enter **CTRL+C** in the terminal pane, to stop the local web server.

## Summary

In this exercise, you deployed and tested a Claude model in Microsoft Foundry, then completed a Flask client application in Visual Studio Code to interact with the model using Entra ID authentication, text prompts, and uploaded images.

If you have finished exploring Microsoft Foundry, you should delete the Azure resources created in this lab to avoid unnecessary utilization charges.
