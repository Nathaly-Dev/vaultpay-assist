import { useId } from "react";
import type { ServiceStatus } from "../api";
import wordmark from "../design-system/logo/vaultpay-wordmark-on-dark.svg";
import { type Conversation, conversationTitle, minutesLeft } from "../history";
import { Icon } from "../icons";
import { nextTheme, type Theme } from "../theme";
import { TOPICS } from "../topics";

interface Props {
  topicId: string | null;
  onTopic: (id: string) => void;
  onNewConversation: () => void;
  status: ServiceStatus | null;
  theme: Theme;
  onTheme: (theme: Theme) => void;
  conversations: Conversation[];
  currentId: string;
  onOpen: (id: string) => void;
  // Com o modelo respondendo, trocar de conversa poria a resposta na conversa errada.
  locked: boolean;
  // Só na gaveta do celular: mostra o botão de fechar.
  onClose?: () => void;
}

// Só aparece quando há problema: atendimento normal não precisa de aviso.
// Estado = cor + ícone + rótulo, nunca só cor.
const TROUBLE = {
  degraded: { className: "vp-note vp-note--warning", icon: "warning", label: "Atendimento instável" },
  offline: { className: "vp-note vp-note--danger", icon: "alert", label: "Atendimento fora do ar" },
} as const;

export function Sidebar(props: Props) {
  const { topicId, onTopic, onNewConversation, status, theme, onTheme } = props;
  const { conversations, currentId, onOpen, locked, onClose } = props;
  const trouble = status && status !== "ok" ? TROUBLE[status] : null;
  // O menu existe duas vezes na página (fixo no PC, gaveta no celular): ids não podem repetir.
  const id = useId();
  return (
    // Painel da marca: grafite nos dois temas, então o logo é sempre a versão para fundo escuro.
    <aside className="sidebar vp-brand-panel" aria-label="Menu">
      <div className="brand">
        <img src={wordmark} alt="VaultPay" />
        <span className="brand__product">Assist</span>
        {onClose && (
          <button className="vp-btn vp-btn--icon brand__close" type="button" onClick={onClose}>
            <Icon name="close" />
            <span className="vp-sr-only">Fechar menu</span>
          </button>
        )}
      </div>

      <button className="vp-btn" type="button" onClick={onNewConversation}>
        <Icon name="plus" />
        Nova conversa
      </button>

      <div className="sidebar__scroll">
        {conversations.length > 0 && (
          <nav aria-labelledby={`${id}-history`}>
            <p className="sidebar__label" id={`${id}-history`}>
              Conversas nesta aba
            </p>
            {conversations.map((c) => (
              <button
                key={c.id}
                className="vp-nav-item history-item"
                type="button"
                aria-current={c.id === currentId ? "true" : undefined}
                disabled={locked && c.id !== currentId}
                onClick={() => onOpen(c.id)}
              >
                <Icon name="chat" />
                <span className="history-item__text">
                  <span className="history-item__title">{conversationTitle(c)}</span>
                  <span className="history-item__meta">expira em {minutesLeft(c)} min</span>
                </span>
              </button>
            ))}
          </nav>
        )}

        <nav aria-labelledby={`${id}-topics`}>
          <p className="sidebar__label" id={`${id}-topics`}>
            Assuntos
          </p>
          {TOPICS.map((topic) => (
            <button
              key={topic.id}
              className="vp-nav-item"
              type="button"
              aria-current={topic.id === topicId ? "true" : undefined}
              onClick={() => onTopic(topic.id)}
            >
              <Icon name={topic.icon} />
              {topic.label}
            </button>
          ))}
        </nav>
      </div>

      <div className="sidebar__footer">
        {trouble && (
          <p className={trouble.className} role="status">
            <Icon name={trouble.icon} />
            {trouble.label}
          </p>
        )}
        <div className="sidebar__foot">
          <button
            className="vp-btn vp-btn--icon"
            type="button"
            title={theme === "dark" ? "Mudar para o tema claro" : "Mudar para o tema escuro"}
            onClick={() => onTheme(nextTheme(theme))}
          >
            <Icon name={theme === "dark" ? "sun" : "moon"} />
            <span className="vp-sr-only">{theme === "dark" ? "Mudar para o tema claro" : "Mudar para o tema escuro"}</span>
          </button>
          <p className="sidebar__disclaimer">VaultPay é uma empresa fictícia, criada para portfólio.</p>
        </div>
      </div>
    </aside>
  );
}
