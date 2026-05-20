import axios from "axios";
import config from "../../config";

const BASE_URL = config.apiUrl;
const API_URL = BASE_URL + '/chat'

export async function sendChatMessage(question: string,uuid:string) {
  try {
    const res=await axios.post(API_URL, null, {
              params: {
              input_msg: question,
              uuid: uuid
            }
          });
    return {
      ok: true,
      answer: Array.isArray(res.data)
            ? res.data[0]?.text ?? "I could not find an answer in the policies."
            : typeof res.data === "string"
            ? res.data
            : "I could not find an answer in the policies.",
    };
  } catch (err: unknown) {
    const message =
      err instanceof Error ? err.message : "Request failed unexpectedly";

    return {
      ok: false,
      answer: `Error: ${message}`,
    };
  }
}
