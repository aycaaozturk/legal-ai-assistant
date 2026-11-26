--
-- PostgreSQL database dump
--

\restrict LT2mw1Aux42t6q2vagLFwmabgjB8Ld1DgqXHsZacNfSu1W7UMJNX9lKPihPJVl4

-- Dumped from database version 18.6 (Ubuntu 18.6-0ubuntu0.26.04.1)
-- Dumped by pg_dump version 18.6 (Ubuntu 18.6-0ubuntu0.26.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: vector; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA public;


--
-- Name: EXTENSION vector; Type: COMMENT; Schema: -; Owner: -
--

COMMENT ON EXTENSION vector IS 'vector data type and ivfflat and hnsw access methods';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: legal_chunks; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.legal_chunks (
    id integer NOT NULL,
    legal_source_id integer,
    section text NOT NULL,
    title text,
    text text NOT NULL,
    status text,
    valid_from date,
    valid_to date,
    retrieved_at timestamp without time zone,
    content_hash text NOT NULL,
    embedding public.vector(384),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- Name: legal_chunks_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.legal_chunks_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: legal_chunks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.legal_chunks_id_seq OWNED BY public.legal_chunks.id;


--
-- Name: legal_sources; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.legal_sources (
    id integer NOT NULL,
    law text NOT NULL,
    source_name text NOT NULL,
    source_url text,
    upstream_url text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- Name: legal_sources_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.legal_sources_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: legal_sources_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.legal_sources_id_seq OWNED BY public.legal_sources.id;


--
-- Name: legal_chunks id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_chunks ALTER COLUMN id SET DEFAULT nextval('public.legal_chunks_id_seq'::regclass);


--
-- Name: legal_sources id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_sources ALTER COLUMN id SET DEFAULT nextval('public.legal_sources_id_seq'::regclass);


--
-- Name: legal_chunks legal_chunks_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_chunks
    ADD CONSTRAINT legal_chunks_pkey PRIMARY KEY (id);


--
-- Name: legal_sources legal_sources_law_source_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_sources
    ADD CONSTRAINT legal_sources_law_source_name_key UNIQUE (law, source_name);


--
-- Name: legal_sources legal_sources_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_sources
    ADD CONSTRAINT legal_sources_pkey PRIMARY KEY (id);


--
-- Name: legal_chunks unique_legal_chunk_version; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_chunks
    ADD CONSTRAINT unique_legal_chunk_version UNIQUE (legal_source_id, section, content_hash);


--
-- Name: legal_chunks legal_chunks_legal_source_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.legal_chunks
    ADD CONSTRAINT legal_chunks_legal_source_id_fkey FOREIGN KEY (legal_source_id) REFERENCES public.legal_sources(id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict LT2mw1Aux42t6q2vagLFwmabgjB8Ld1DgqXHsZacNfSu1W7UMJNX9lKPihPJVl4

