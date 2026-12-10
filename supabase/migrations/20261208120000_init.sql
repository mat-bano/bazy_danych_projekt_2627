-- Migracja startowa: schemat istniejących tabel.
-- Tabele zostały wcześniej utworzone w panelu Supabase i zawierają dane z CSV,
-- dlatego wszędzie jest "if not exists". Na produkcji ta migracja nic nie zmienia.

create table if not exists public.stops (
  stop_id integer NOT null,
  stop_name character varying(50),
  street character varying(50),
  zone character varying(1) ON DEFAULT SET 'A',
  on_request boolean NOT NULL,
  constraint stops_pkey primary key (stop_id)
  constraint stop_id_check CHECK (stop_id > 0)
);

create table if not exists public.employees (
  first_name character varying NOT null,
  last_name character varying NOT null,
  eid integer NOT null,
  raports_to integer ON DEFAULT SET null,
  driving_permissions character varying ON DEFAULT SET null,
  constraint employees_pkey primary key (eid)
);

create table if not exists public.vehicles (
  vehicle_id integer not null,
  driving_permissions character varying(25),
  type character varying(25),
  name character varying(50),
  year_of_production integer,
  quantity integer,
  capacity integer,
  is_accessible boolean,
  constraint vehicles_pkey primary key (vehicle_id),
  constraint vehicles_capacity_check check (capacity >= 0),
  constraint vehicles_quantity_check check (quantity >= 0),
  constraint vehicles_year_of_production_check check (year_of_production > 1800)
);

create table if not exists public.lines (
  line_id integer NOT null,
  line_number integer,
  type character varying(40),
  first_stop_id integer,
  last_stop_id integer,
  is_nightly boolean,
  constraint lines_pkey primary key (line_id),
  constraint lines_first_stop_id_fkey foreign key (first_stop_id) references public.stops (stop_id),
  constraint lines_last_stop_id_fkey foreign key (last_stop_id) references public.stops (stop_id)
);

create table if not exists public.trips (
  trip_id integer NOT null,
  line_id integer,
  last_stop_id integer,
  constraint trips_pkey primary key (trip_id),
  constraint trips_last_stop_id_fkey foreign key (last_stop_id) references public.stops (stop_id),
  constraint trips_line_id_fkey foreign key (line_id) references public.lines (line_id)
);

create table if not exists public.departures (
  dep_id integer NOT null,
  trip_id integer,
  stop_id integer,
  departure_time time without time zone null,
  stop_sequence integer,
  constraint departures_pkey primary key (dep_id),
  constraint c1 foreign key (stop_id) references public.stops (stop_id),
  constraint c2 foreign key (trip_id) references public.trips (trip_id)
);
