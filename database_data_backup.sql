--
-- PostgreSQL database dump
--

-- Dumped from database version 16.9 (Ubuntu 16.9-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.9 (Ubuntu 16.9-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: auth_group; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_group (id, name) FROM stdin;
\.


--
-- Data for Name: django_content_type; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_content_type (id, app_label, model) FROM stdin;
1	admin	logentry
2	auth	permission
3	auth	group
4	auth	user
5	contenttypes	contenttype
6	sessions	session
7	tourism	category
8	tourism	contact
9	tourism	pricing
10	tourism	destination
11	tourism	activity
12	tourism	destinationimage
13	tourism	faq
14	tourism	gallery
15	tourism	resort
16	tourism	review
17	tourism	service
18	tourism	shopitem
19	tourism	tour
20	tourism	blog
21	tourism	tourguide
22	tourism	aboutsection
23	tourism	brandlogo
24	tourism	counter
25	tourism	heroslide
26	tourism	newslettersubscription
27	tourism	sitesettings
28	tourism	testimonial
29	tourism	servicetype
30	tourism	accommodationlocation
31	tourism	cartype
32	tourism	packagetype
33	tourism	navigation
34	tourism	accommodationtype
35	tourism	amenity
36	tourism	accommodation
37	tourism	accommodationbooking
38	tourism	accommodationimage
39	tourism	socialmedialink
40	tourism	socialmediapost
41	tourism	airbnbaboutsection
42	tourism	airbnbblogpost
43	tourism	airbnbblogsection
44	tourism	airbnbcontactsection
45	tourism	airbnbexploresection
46	tourism	airbnbheroslide
47	tourism	airbnbpropertysection
48	tourism	airbnbteamsection
49	tourism	airbnbtestimonial
50	tourism	airbnbaccommodation
51	tourism	airbnbteammember
52	tourism	airbnbtestimonialsection
53	tourism	airticketaboutsection
54	tourism	airticketagent
55	tourism	airticketblogpost
56	tourism	airticketbrand
57	tourism	airticketcategory
58	tourism	airticketcontact
59	tourism	airticketdestination
60	tourism	airticketheroslide
61	tourism	airticketservice
62	tourism	airtickettestimonial
63	tourism	airticketgallery
64	tourism	airtickettour
65	tourism	airtickettoursection
66	tourism	airticketsubheroslide
67	tourism	touraboutsection
68	tourism	tourcategory
69	tourism	tourdestination
70	tourism	tourheroslide
71	tourism	tourservice
72	tourism	tourgallery
73	tourism	tourguideprofile
74	tourism	tourtestimonial
75	tourism	touroffer
76	tourism	aboutpage
\.


--
-- Data for Name: auth_permission; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_permission (id, name, content_type_id, codename) FROM stdin;
1	Can add log entry	1	add_logentry
2	Can change log entry	1	change_logentry
3	Can delete log entry	1	delete_logentry
4	Can view log entry	1	view_logentry
5	Can add permission	2	add_permission
6	Can change permission	2	change_permission
7	Can delete permission	2	delete_permission
8	Can view permission	2	view_permission
9	Can add group	3	add_group
10	Can change group	3	change_group
11	Can delete group	3	delete_group
12	Can view group	3	view_group
13	Can add user	4	add_user
14	Can change user	4	change_user
15	Can delete user	4	delete_user
16	Can view user	4	view_user
17	Can add content type	5	add_contenttype
18	Can change content type	5	change_contenttype
19	Can delete content type	5	delete_contenttype
20	Can view content type	5	view_contenttype
21	Can add session	6	add_session
22	Can change session	6	change_session
23	Can delete session	6	delete_session
24	Can view session	6	view_session
25	Can add category	7	add_category
26	Can change category	7	change_category
27	Can delete category	7	delete_category
28	Can view category	7	view_category
29	Can add contact	8	add_contact
30	Can change contact	8	change_contact
31	Can delete contact	8	delete_contact
32	Can view contact	8	view_contact
33	Can add pricing	9	add_pricing
34	Can change pricing	9	change_pricing
35	Can delete pricing	9	delete_pricing
36	Can view pricing	9	view_pricing
37	Can add destination	10	add_destination
38	Can change destination	10	change_destination
39	Can delete destination	10	delete_destination
40	Can view destination	10	view_destination
41	Can add activity	11	add_activity
42	Can change activity	11	change_activity
43	Can delete activity	11	delete_activity
44	Can view activity	11	view_activity
45	Can add destination image	12	add_destinationimage
46	Can change destination image	12	change_destinationimage
47	Can delete destination image	12	delete_destinationimage
48	Can view destination image	12	view_destinationimage
49	Can add FAQ	13	add_faq
50	Can change FAQ	13	change_faq
51	Can delete FAQ	13	delete_faq
52	Can view FAQ	13	view_faq
53	Can add gallery	14	add_gallery
54	Can change gallery	14	change_gallery
55	Can delete gallery	14	delete_gallery
56	Can view gallery	14	view_gallery
57	Can add resort	15	add_resort
58	Can change resort	15	change_resort
59	Can delete resort	15	delete_resort
60	Can view resort	15	view_resort
61	Can add review	16	add_review
62	Can change review	16	change_review
63	Can delete review	16	delete_review
64	Can view review	16	view_review
65	Can add service	17	add_service
66	Can change service	17	change_service
67	Can delete service	17	delete_service
68	Can view service	17	view_service
69	Can add shop item	18	add_shopitem
70	Can change shop item	18	change_shopitem
71	Can delete shop item	18	delete_shopitem
72	Can view shop item	18	view_shopitem
73	Can add tour	19	add_tour
74	Can change tour	19	change_tour
75	Can delete tour	19	delete_tour
76	Can view tour	19	view_tour
77	Can add blog	20	add_blog
78	Can change blog	20	change_blog
79	Can delete blog	20	delete_blog
80	Can view blog	20	view_blog
81	Can add tour guide	21	add_tourguide
82	Can change tour guide	21	change_tourguide
83	Can delete tour guide	21	delete_tourguide
84	Can view tour guide	21	view_tourguide
85	Can add About Section	22	add_aboutsection
86	Can change About Section	22	change_aboutsection
87	Can delete About Section	22	delete_aboutsection
88	Can view About Section	22	view_aboutsection
89	Can add Brand Logo	23	add_brandlogo
90	Can change Brand Logo	23	change_brandlogo
91	Can delete Brand Logo	23	delete_brandlogo
92	Can view Brand Logo	23	view_brandlogo
93	Can add Counter/Statistic	24	add_counter
94	Can change Counter/Statistic	24	change_counter
95	Can delete Counter/Statistic	24	delete_counter
96	Can view Counter/Statistic	24	view_counter
97	Can add Hero Slide	25	add_heroslide
98	Can change Hero Slide	25	change_heroslide
99	Can delete Hero Slide	25	delete_heroslide
100	Can view Hero Slide	25	view_heroslide
101	Can add Newsletter Subscription	26	add_newslettersubscription
102	Can change Newsletter Subscription	26	change_newslettersubscription
103	Can delete Newsletter Subscription	26	delete_newslettersubscription
104	Can view Newsletter Subscription	26	view_newslettersubscription
105	Can add Site Settings	27	add_sitesettings
106	Can change Site Settings	27	change_sitesettings
107	Can delete Site Settings	27	delete_sitesettings
108	Can view Site Settings	27	view_sitesettings
109	Can add testimonial	28	add_testimonial
110	Can change testimonial	28	change_testimonial
111	Can delete testimonial	28	delete_testimonial
112	Can view testimonial	28	view_testimonial
113	Can add Service Type	29	add_servicetype
114	Can change Service Type	29	change_servicetype
115	Can delete Service Type	29	delete_servicetype
116	Can view Service Type	29	view_servicetype
117	Can add Accommodation Location	30	add_accommodationlocation
118	Can change Accommodation Location	30	change_accommodationlocation
119	Can delete Accommodation Location	30	delete_accommodationlocation
120	Can view Accommodation Location	30	view_accommodationlocation
121	Can add Car Type	31	add_cartype
122	Can change Car Type	31	change_cartype
123	Can delete Car Type	31	delete_cartype
124	Can view Car Type	31	view_cartype
125	Can add Package Type	32	add_packagetype
126	Can change Package Type	32	change_packagetype
127	Can delete Package Type	32	delete_packagetype
128	Can view Package Type	32	view_packagetype
129	Can add Navigation Item	33	add_navigation
130	Can change Navigation Item	33	change_navigation
131	Can delete Navigation Item	33	delete_navigation
132	Can view Navigation Item	33	view_navigation
133	Can add Accommodation Type	34	add_accommodationtype
134	Can change Accommodation Type	34	change_accommodationtype
135	Can delete Accommodation Type	34	delete_accommodationtype
136	Can view Accommodation Type	34	view_accommodationtype
137	Can add amenity	35	add_amenity
138	Can change amenity	35	change_amenity
139	Can delete amenity	35	delete_amenity
140	Can view amenity	35	view_amenity
141	Can add accommodation	36	add_accommodation
142	Can change accommodation	36	change_accommodation
143	Can delete accommodation	36	delete_accommodation
144	Can view accommodation	36	view_accommodation
145	Can add Accommodation Booking	37	add_accommodationbooking
146	Can change Accommodation Booking	37	change_accommodationbooking
147	Can delete Accommodation Booking	37	delete_accommodationbooking
148	Can view Accommodation Booking	37	view_accommodationbooking
149	Can add accommodation image	38	add_accommodationimage
150	Can change accommodation image	38	change_accommodationimage
151	Can delete accommodation image	38	delete_accommodationimage
152	Can view accommodation image	38	view_accommodationimage
153	Can add Social Media Link	39	add_socialmedialink
154	Can change Social Media Link	39	change_socialmedialink
155	Can delete Social Media Link	39	delete_socialmedialink
156	Can view Social Media Link	39	view_socialmedialink
157	Can add Social Media Post	40	add_socialmediapost
158	Can change Social Media Post	40	change_socialmediapost
159	Can delete Social Media Post	40	delete_socialmediapost
160	Can view Social Media Post	40	view_socialmediapost
161	Can add Airbnb About Section	41	add_airbnbaboutsection
162	Can change Airbnb About Section	41	change_airbnbaboutsection
163	Can delete Airbnb About Section	41	delete_airbnbaboutsection
164	Can view Airbnb About Section	41	view_airbnbaboutsection
165	Can add Airbnb Blog Post	42	add_airbnbblogpost
166	Can change Airbnb Blog Post	42	change_airbnbblogpost
167	Can delete Airbnb Blog Post	42	delete_airbnbblogpost
168	Can view Airbnb Blog Post	42	view_airbnbblogpost
169	Can add Airbnb Blog Section	43	add_airbnbblogsection
170	Can change Airbnb Blog Section	43	change_airbnbblogsection
171	Can delete Airbnb Blog Section	43	delete_airbnbblogsection
172	Can view Airbnb Blog Section	43	view_airbnbblogsection
173	Can add Airbnb Contact Section	44	add_airbnbcontactsection
174	Can change Airbnb Contact Section	44	change_airbnbcontactsection
175	Can delete Airbnb Contact Section	44	delete_airbnbcontactsection
176	Can view Airbnb Contact Section	44	view_airbnbcontactsection
177	Can add Airbnb Explore Section	45	add_airbnbexploresection
178	Can change Airbnb Explore Section	45	change_airbnbexploresection
179	Can delete Airbnb Explore Section	45	delete_airbnbexploresection
180	Can view Airbnb Explore Section	45	view_airbnbexploresection
181	Can add Airbnb Hero Slide	46	add_airbnbheroslide
182	Can change Airbnb Hero Slide	46	change_airbnbheroslide
183	Can delete Airbnb Hero Slide	46	delete_airbnbheroslide
184	Can view Airbnb Hero Slide	46	view_airbnbheroslide
185	Can add Airbnb Property Section	47	add_airbnbpropertysection
186	Can change Airbnb Property Section	47	change_airbnbpropertysection
187	Can delete Airbnb Property Section	47	delete_airbnbpropertysection
188	Can view Airbnb Property Section	47	view_airbnbpropertysection
189	Can add Airbnb Team Section	48	add_airbnbteamsection
190	Can change Airbnb Team Section	48	change_airbnbteamsection
191	Can delete Airbnb Team Section	48	delete_airbnbteamsection
192	Can view Airbnb Team Section	48	view_airbnbteamsection
193	Can add Airbnb Testimonial	49	add_airbnbtestimonial
194	Can change Airbnb Testimonial	49	change_airbnbtestimonial
195	Can delete Airbnb Testimonial	49	delete_airbnbtestimonial
196	Can view Airbnb Testimonial	49	view_airbnbtestimonial
197	Can add Airbnb Accommodation	50	add_airbnbaccommodation
198	Can change Airbnb Accommodation	50	change_airbnbaccommodation
199	Can delete Airbnb Accommodation	50	delete_airbnbaccommodation
200	Can view Airbnb Accommodation	50	view_airbnbaccommodation
201	Can add Airbnb Team Member	51	add_airbnbteammember
202	Can change Airbnb Team Member	51	change_airbnbteammember
203	Can delete Airbnb Team Member	51	delete_airbnbteammember
204	Can view Airbnb Team Member	51	view_airbnbteammember
205	Can add Airbnb Testimonial Section	52	add_airbnbtestimonialsection
206	Can change Airbnb Testimonial Section	52	change_airbnbtestimonialsection
207	Can delete Airbnb Testimonial Section	52	delete_airbnbtestimonialsection
208	Can view Airbnb Testimonial Section	52	view_airbnbtestimonialsection
209	Can add Air Ticket About Section	53	add_airticketaboutsection
210	Can change Air Ticket About Section	53	change_airticketaboutsection
211	Can delete Air Ticket About Section	53	delete_airticketaboutsection
212	Can view Air Ticket About Section	53	view_airticketaboutsection
213	Can add Air Ticket Agent	54	add_airticketagent
214	Can change Air Ticket Agent	54	change_airticketagent
215	Can delete Air Ticket Agent	54	delete_airticketagent
216	Can view Air Ticket Agent	54	view_airticketagent
217	Can add Air Ticket Blog Post	55	add_airticketblogpost
218	Can change Air Ticket Blog Post	55	change_airticketblogpost
219	Can delete Air Ticket Blog Post	55	delete_airticketblogpost
220	Can view Air Ticket Blog Post	55	view_airticketblogpost
221	Can add Air Ticket Brand	56	add_airticketbrand
222	Can change Air Ticket Brand	56	change_airticketbrand
223	Can delete Air Ticket Brand	56	delete_airticketbrand
224	Can view Air Ticket Brand	56	view_airticketbrand
225	Can add Air Ticket Category	57	add_airticketcategory
226	Can change Air Ticket Category	57	change_airticketcategory
227	Can delete Air Ticket Category	57	delete_airticketcategory
228	Can view Air Ticket Category	57	view_airticketcategory
229	Can add Air Ticket Contact	58	add_airticketcontact
230	Can change Air Ticket Contact	58	change_airticketcontact
231	Can delete Air Ticket Contact	58	delete_airticketcontact
232	Can view Air Ticket Contact	58	view_airticketcontact
233	Can add Air Ticket Destination	59	add_airticketdestination
234	Can change Air Ticket Destination	59	change_airticketdestination
235	Can delete Air Ticket Destination	59	delete_airticketdestination
236	Can view Air Ticket Destination	59	view_airticketdestination
237	Can add Air Ticket Hero Slide	60	add_airticketheroslide
238	Can change Air Ticket Hero Slide	60	change_airticketheroslide
239	Can delete Air Ticket Hero Slide	60	delete_airticketheroslide
240	Can view Air Ticket Hero Slide	60	view_airticketheroslide
241	Can add Air Ticket Service	61	add_airticketservice
242	Can change Air Ticket Service	61	change_airticketservice
243	Can delete Air Ticket Service	61	delete_airticketservice
244	Can view Air Ticket Service	61	view_airticketservice
245	Can add Air Ticket Testimonial	62	add_airtickettestimonial
246	Can change Air Ticket Testimonial	62	change_airtickettestimonial
247	Can delete Air Ticket Testimonial	62	delete_airtickettestimonial
248	Can view Air Ticket Testimonial	62	view_airtickettestimonial
249	Can add Air Ticket Gallery	63	add_airticketgallery
250	Can change Air Ticket Gallery	63	change_airticketgallery
251	Can delete Air Ticket Gallery	63	delete_airticketgallery
252	Can view Air Ticket Gallery	63	view_airticketgallery
253	Can add Air Ticket Tour Package	64	add_airtickettour
254	Can change Air Ticket Tour Package	64	change_airtickettour
255	Can delete Air Ticket Tour Package	64	delete_airtickettour
256	Can view Air Ticket Tour Package	64	view_airtickettour
257	Can add Air Ticket Tour Section	65	add_airtickettoursection
258	Can change Air Ticket Tour Section	65	change_airtickettoursection
259	Can delete Air Ticket Tour Section	65	delete_airtickettoursection
260	Can view Air Ticket Tour Section	65	view_airtickettoursection
261	Can add Air Ticket Sub Hero Slide	66	add_airticketsubheroslide
262	Can change Air Ticket Sub Hero Slide	66	change_airticketsubheroslide
263	Can delete Air Ticket Sub Hero Slide	66	delete_airticketsubheroslide
264	Can view Air Ticket Sub Hero Slide	66	view_airticketsubheroslide
265	Can add Tour About Section	67	add_touraboutsection
266	Can change Tour About Section	67	change_touraboutsection
267	Can delete Tour About Section	67	delete_touraboutsection
268	Can view Tour About Section	67	view_touraboutsection
269	Can add Tour Category	68	add_tourcategory
270	Can change Tour Category	68	change_tourcategory
271	Can delete Tour Category	68	delete_tourcategory
272	Can view Tour Category	68	view_tourcategory
273	Can add Tour Destination	69	add_tourdestination
274	Can change Tour Destination	69	change_tourdestination
275	Can delete Tour Destination	69	delete_tourdestination
276	Can view Tour Destination	69	view_tourdestination
277	Can add Tour Hero Slide	70	add_tourheroslide
278	Can change Tour Hero Slide	70	change_tourheroslide
279	Can delete Tour Hero Slide	70	delete_tourheroslide
280	Can view Tour Hero Slide	70	view_tourheroslide
281	Can add Tour Service	71	add_tourservice
282	Can change Tour Service	71	change_tourservice
283	Can delete Tour Service	71	delete_tourservice
284	Can view Tour Service	71	view_tourservice
285	Can add Tour Gallery	72	add_tourgallery
286	Can change Tour Gallery	72	change_tourgallery
287	Can delete Tour Gallery	72	delete_tourgallery
288	Can view Tour Gallery	72	view_tourgallery
289	Can add Tour Guide Profile	73	add_tourguideprofile
290	Can change Tour Guide Profile	73	change_tourguideprofile
291	Can delete Tour Guide Profile	73	delete_tourguideprofile
292	Can view Tour Guide Profile	73	view_tourguideprofile
293	Can add Tour Testimonial	74	add_tourtestimonial
294	Can change Tour Testimonial	74	change_tourtestimonial
295	Can delete Tour Testimonial	74	delete_tourtestimonial
296	Can view Tour Testimonial	74	view_tourtestimonial
297	Can add Tour Offer	75	add_touroffer
298	Can change Tour Offer	75	change_touroffer
299	Can delete Tour Offer	75	delete_touroffer
300	Can view Tour Offer	75	view_touroffer
301	Can add About Page	76	add_aboutpage
302	Can change About Page	76	change_aboutpage
303	Can delete About Page	76	delete_aboutpage
304	Can view About Page	76	view_aboutpage
\.


--
-- Data for Name: auth_group_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_group_permissions (id, group_id, permission_id) FROM stdin;
\.


--
-- Data for Name: auth_user; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) FROM stdin;
2	pbkdf2_sha256$1000000$MmwZ0kezsBzC2aB6Itq4Do$n9YeLwc9eFAh8V8cYH7cgkqu7dB4Fo5+MoYzl+x63Po=	2025-09-07 01:36:51.473359+00	t	admin			admin@dzsoftech.net	t	t	2025-09-06 17:32:29.041569+00
\.


--
-- Data for Name: auth_user_groups; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user_groups (id, user_id, group_id) FROM stdin;
\.


--
-- Data for Name: auth_user_user_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user_user_permissions (id, user_id, permission_id) FROM stdin;
\.


--
-- Data for Name: django_admin_log; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_admin_log (id, action_time, object_id, object_repr, action_flag, change_message, content_type_id, user_id) FROM stdin;
1	2025-09-06 23:45:10.575817+00	1	The best Tour and Safari	1	[{"added": {}}]	25	2
2	2025-09-06 23:50:51.098287+00	2	Zanzibar Beaches	2	[{"changed": {"fields": ["Main image"]}}]	10	2
3	2025-09-07 00:09:55.738896+00	1	Tour Hero Slide: The best Holiday	1	[{"added": {}}]	70	2
4	2025-09-07 01:26:27.953982+00	1	Services	1	[{"added": {}}]	33	2
5	2025-09-07 01:28:08.735545+00	2	Services > Ticketing	1	[{"added": {}}]	33	2
6	2025-09-07 01:28:37.836281+00	1	Services > Services	2	[{"changed": {"fields": ["Parent", "Link type"]}}]	33	2
7	2025-09-07 01:37:12.253232+00	2	Services > Ticketing	2	[{"changed": {"fields": ["Is active"]}}]	33	2
8	2025-09-07 01:37:37.129325+00	2	Services > Ticketing	2	[{"changed": {"fields": ["Is active"]}}]	33	2
9	2025-09-07 01:38:26.653794+00	1	Services	2	[]	33	2
10	2025-09-07 01:40:11.772927+00	1	Services	2	[{"changed": {"fields": ["Url"]}}]	33	2
11	2025-09-07 01:41:01.7753+00	1	Services	2	[{"changed": {"fields": ["Url"]}}]	33	2
12	2025-09-07 01:41:32.521311+00	3	Services > Air BnB	1	[{"added": {}}]	33	2
13	2025-09-07 01:43:24.564028+00	4	Services > Packages	1	[{"added": {}}]	33	2
14	2025-09-07 01:46:05.452462+00	5	About Us	1	[{"added": {}}]	33	2
15	2025-09-07 02:04:22.147166+00	1	About Page - About Our Travel Company	2	[{"changed": {"fields": ["Hero subtitle"]}}]	76	2
\.


--
-- Data for Name: django_migrations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_migrations (id, app, name, applied) FROM stdin;
1	contenttypes	0001_initial	2025-09-06 16:33:40.570478+00
2	auth	0001_initial	2025-09-06 16:33:40.604891+00
3	admin	0001_initial	2025-09-06 16:33:40.615382+00
4	admin	0002_logentry_remove_auto_add	2025-09-06 16:33:40.619982+00
5	admin	0003_logentry_add_action_flag_choices	2025-09-06 16:33:40.623728+00
6	contenttypes	0002_remove_content_type_name	2025-09-06 16:33:40.631593+00
7	auth	0002_alter_permission_name_max_length	2025-09-06 16:33:40.635535+00
8	auth	0003_alter_user_email_max_length	2025-09-06 16:33:40.639671+00
9	auth	0004_alter_user_username_opts	2025-09-06 16:33:40.643411+00
10	auth	0005_alter_user_last_login_null	2025-09-06 16:33:40.650235+00
11	auth	0006_require_contenttypes_0002	2025-09-06 16:33:40.651245+00
12	auth	0007_alter_validators_add_error_messages	2025-09-06 16:33:40.656815+00
13	auth	0008_alter_user_username_max_length	2025-09-06 16:33:40.663817+00
14	auth	0009_alter_user_last_name_max_length	2025-09-06 16:33:40.668967+00
15	auth	0010_alter_group_name_max_length	2025-09-06 16:33:40.675257+00
16	auth	0011_update_proxy_permissions	2025-09-06 16:33:40.679641+00
17	auth	0012_alter_user_first_name_max_length	2025-09-06 16:33:40.684019+00
18	sessions	0001_initial	2025-09-06 16:33:40.69093+00
19	tourism	0001_initial	2025-09-06 16:33:40.906947+00
20	tourism	0002_aboutsection_brandlogo_counter_heroslide_and_more	2025-09-06 16:33:41.381747+00
21	tourism	0003_servicetype_accommodationlocation	2025-09-06 16:33:41.462997+00
22	tourism	0004_cartype_packagetype	2025-09-06 16:33:41.476163+00
23	tourism	0005_navigation	2025-09-06 16:33:41.485393+00
24	tourism	0006_accommodationtype_amenity_accommodation_and_more	2025-09-06 16:33:41.580105+00
25	tourism	0007_socialmedialink_socialmediapost	2025-09-06 16:33:41.587342+00
26	tourism	0008_airbnbaboutsection_airbnbblogpost_airbnbblogsection_and_more	2025-09-06 16:33:41.622929+00
27	tourism	0009_airbnbpropertysection_background_image_and_more	2025-09-06 16:33:41.627858+00
28	tourism	0010_airbnbaccommodation	2025-09-06 16:33:41.636602+00
29	tourism	0011_airbnbexploresection_gallery_image_1_and_more	2025-09-06 16:33:41.650429+00
30	tourism	0012_airbnbteammember	2025-09-06 16:33:41.655824+00
31	tourism	0013_airbnbtestimonialsection	2025-09-06 16:33:41.659659+00
32	tourism	0014_airticketaboutsection_airticketagent_and_more	2025-09-06 16:33:41.72367+00
33	tourism	0015_add_video_to_airticket_heroslide	2025-09-06 16:33:41.730329+00
34	tourism	0016_add_image3_to_airticket_about_section	2025-09-06 16:33:41.732915+00
35	tourism	0017_airtickettoursection	2025-09-06 16:33:41.737896+00
36	tourism	0018_airticketsubheroslide	2025-09-06 16:33:41.742109+00
37	tourism	0019_touraboutsection_tourcategory_tourdestination_and_more	2025-09-06 16:33:41.830721+00
38	tourism	0020_touroffer	2025-09-06 16:33:41.86218+00
39	tourism	0021_add_aboutpage_model	2025-09-07 01:52:23.697729+00
\.


--
-- Data for Name: django_session; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_session (session_key, session_data, expire_date) FROM stdin;
gl2xysks9qafrhc20xveo476rqa9yxq1	.eJxVjDsOwjAQRO_iGllZf2IvJX3OYK1_OIBsKU4qxN1JpBRQzrw382aOtrW4rafFzZFdGbDLb-cpPFM9QHxQvTceWl2X2fND4SftfGoxvW6n-3dQqJd9rTSQQsBhFAQDBQATMGWBKLzJRstoMqEFq5HiGBXgHiTlIFVONlj2-QK_Ojdc:1uuwNv:x3-wOGOOECRdqdii3ozo4EWH3cv4ikUxY0hC6zdnQNY	2025-09-06 18:07:31.158849+00
2buz4m2y4vph0h0ihhqix41k47t6i1m4	.eJxVjMEOwiAQRP-FsyGwhW7x6L3fQJYuSNVAUtqT8d9tkx70NMm8N_MWnrY1-63Fxc8srgLE5bcLND1jOQA_qNyrnGpZlznIQ5EnbXKsHF-30_07yNTyvraMHQQzKdQIRH1gALQ26Og0OUe6h6CcVhgH01EaIu5hEiCTxcRWfL7Jojds:1uv2Tg:Vn8yu2OfGEv8CEwND-_rQUg3WSxUoOk5F9EZfO4FUSA	2025-09-07 00:37:52.212467+00
2vr6hhm63gmpxbs2o46exgxg2l173kcu	.eJxVjMEOwiAQRP-FsyGwhW7x6L3fQJYuSNVAUtqT8d9tkx70NMm8N_MWnrY1-63Fxc8srgLE5bcLND1jOQA_qNyrnGpZlznIQ5EnbXKsHF-30_07yNTyvraMHQQzKdQIRH1gALQ26Og0OUe6h6CcVhgH01EaIu5hEiCTxcRWfL7Jojds:1uv2YH:QbvK0rl_DXmKWAI1xnfJdjYcrGKp_CBZrWkJUsUmfUw	2025-09-07 00:42:37.872122+00
j0jrjwes3yxyito7owfycyamq1jyvqz8	.eJxVjMEOwiAQRP-FsyGwhW7x6L3fQJYuSNVAUtqT8d9tkx70NMm8N_MWnrY1-63Fxc8srgLE5bcLND1jOQA_qNyrnGpZlznIQ5EnbXKsHF-30_07yNTyvraMHQQzKdQIRH1gALQ26Og0OUe6h6CcVhgH01EaIu5hEiCTxcRWfL7Jojds:1uv4Kp:S97iA53Zrpbhduskb3tX_9TYfNy8_Tf8heuCPM6MvXU	2025-09-07 02:36:51.474773+00
\.


--
-- Data for Name: tourism_aboutpage; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_aboutpage (id, hero_title, hero_subtitle, hero_description, hero_image, main_title, main_content, company_name, established_year, mission_statement, vision_statement, about_image1, about_image2, about_image3, years_experience, happy_customers, destinations_covered, team_members, value1_title, value1_description, value1_icon, value2_title, value2_description, value2_icon, value3_title, value3_description, value3_icon, cta_title, cta_description, cta_button_text, cta_button_link, is_active, created_at, updated_at) FROM stdin;
1	About Our Travel Company	Your Dream Journey Starts Here Now	We are passionate about creating unforgettable travel experiences that connect you with the world's most beautiful destinations.		Our Story	Founded with a passion for travel and exploration, our company has been helping travelers discover amazing destinations around the world. We believe that travel has the power to transform lives, create lasting memories, and bring people together from all walks of life.	DZS Travel & Tours	2020	To provide exceptional travel experiences that inspire, educate, and create lifelong memories while promoting sustainable and responsible tourism.	To be the world's most trusted travel companion, connecting people with extraordinary destinations and authentic cultural experiences.				4	1200	50	25	Expert Guidance	Our experienced travel experts provide personalized recommendations and support throughout your journey.	fas fa-compass	Best Prices	We work with trusted partners to offer competitive prices without compromising on quality.	fas fa-dollar-sign	24/7 Support	Our dedicated support team is available around the clock to assist you whenever you need help.	fas fa-headset	Ready to Start Your Adventure?	Get in touch with our travel experts today and let us help you plan your perfect journey.	Contact Us Today	/contact	t	2025-09-07 02:01:43.246744+00	2025-09-07 02:04:22.146148+00
\.


--
-- Data for Name: tourism_aboutsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_aboutsection (id, subtitle, title, description, image1, image2, image3, feature1_icon, feature1_title, feature1_description, feature2_icon, feature2_title, feature2_description, button_text, button_link, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_accommodationtype; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodationtype (id, name, slug, description, icon_class, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_category; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_category (id, name, slug, description, image, is_active, created_at, updated_at) FROM stdin;
1	Adventure Tours	adventure-tours	Exciting adventure tours for thrill-seekers	categories/adventure.jpg	t	2025-09-06 17:34:09.940702+00	2025-09-06 17:37:35.615276+00
2	Cultural Tours	cultural-tours	Explore local culture and traditions	categories/culture.jpg	t	2025-09-06 17:34:09.942196+00	2025-09-06 17:37:35.617245+00
3	Beach Tours	beach-tours	Relaxing beach destinations and activities	categories/beach.jpg	t	2025-09-06 17:34:09.942923+00	2025-09-06 17:37:35.618482+00
4	Wildlife Safari	wildlife-safari	Amazing wildlife safari experiences and animal encounters	categories/safari.jpg	t	2025-09-07 00:23:39.89143+00	2025-09-07 00:23:39.891446+00
5	City Tours	city-tours	Explore vibrant cities and urban attractions	categories/city.jpg	t	2025-09-07 00:23:39.892986+00	2025-09-07 00:23:39.892991+00
6	Mountain Trekking	mountain-trekking	Challenging mountain trekking and hiking adventures	categories/mountain.jpg	t	2025-09-07 00:23:39.894078+00	2025-09-07 00:23:39.894083+00
\.


--
-- Data for Name: tourism_destination; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_destination (id, name, slug, description, short_description, country, city, address, latitude, longitude, main_image, price, difficulty, duration_days, max_group_size, min_age, featured, rating, review_count, is_active, created_at, updated_at, category_id, accommodation_info, best_time_to_visit, hero_image, highlights, important_notes, local_cuisine, local_culture, overview, transportation, what_to_bring, what_to_expect) FROM stdin;
1	Mount Kilimanjaro	mount-kilimanjaro	Africa's highest peak offering breathtaking views and challenging climbs.	Climb Africa's highest peak with expert guides.	Tanzania	Moshi		\N	\N	/tours/images/kilimanjaro.jpg	2500.00	hard	7	10	0	t	0.00	0	t	2025-09-06 17:34:09.944096+00	2025-09-06 17:34:09.944104+00	1											
3	Serengeti Safari	serengeti-safari	Experience the great migration and witness amazing wildlife.	World-class safari in the famous Serengeti.	Tanzania	Arusha		\N	\N	/tours/images/serengeti.jpg	3200.00	moderate	6	10	0	f	0.00	0	t	2025-09-06 17:34:09.946715+00	2025-09-06 17:34:09.94672+00	1											
2	Zanzibar Beaches	zanzibar-beaches	Pristine white sand beaches with crystal clear waters.	Paradise beaches perfect for relaxation.	Tanzania	Zanzibar		\N	\N	destinations/zanzibar-safari.png	800.00	easy	4	10	0	t	0.00	0	t	2025-09-06 17:34:09.945727+00	2025-09-06 23:50:51.096767+00	3											
\.


--
-- Data for Name: tourism_accommodation; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodation (id, name, slug, description, short_description, host_name, host_image, host_bio, host_response_rate, host_response_time, host_verified, address, neighborhood, latitude, longitude, bedrooms, bathrooms, beds, max_guests, property_size, main_image, price_per_night, cleaning_fee, service_fee_percentage, security_deposit, min_nights, max_nights, check_in_time_start, check_in_time_end, check_out_time, instant_book, cancellation_policy, house_rules, additional_info, rating, review_count, booking_count, featured, is_active, verified, created_at, updated_at, destination_id, accommodation_type_id) FROM stdin;
\.


--
-- Data for Name: tourism_amenity; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_amenity (id, name, icon_class, category, is_active, "order", created_at) FROM stdin;
\.


--
-- Data for Name: tourism_accommodation_amenities; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodation_amenities (id, accommodation_id, amenity_id) FROM stdin;
\.


--
-- Data for Name: tourism_accommodationbooking; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodationbooking (id, booking_reference, guest_name, guest_email, guest_phone, guest_count, adults, children, check_in, check_out, nights, base_price, cleaning_fee, service_fee, security_deposit, total_price, status, special_requests, host_notes, admin_notes, created_at, updated_at, confirmed_at, cancelled_at, accommodation_id) FROM stdin;
\.


--
-- Data for Name: tourism_accommodationimage; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodationimage (id, image, caption, room_type, "order", created_at, accommodation_id) FROM stdin;
\.


--
-- Data for Name: tourism_accommodationlocation; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_accommodationlocation (id, name, location, star_rating, description, image, price_range, is_active, "order", created_at, updated_at, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_activity; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_activity (id, name, slug, activity_type, description, short_description, main_image, price, duration_hours, min_participants, max_participants, min_age, difficulty_level, equipment_provided, requirements, featured, rating, review_count, is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_activity_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_activity_destinations (id, activity_id, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbaboutsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbaboutsection (id, subtitle, title, description, image1, image2, video_url, feature1_icon, feature1_title, feature1_description, feature2_icon, feature2_title, feature2_description, feature3_icon, feature3_title, feature3_description, button_text, button_link, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbaccommodation; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbaccommodation (id, name, slug, description, short_description, bedrooms, bathrooms, max_guests, property_type, main_image, price_per_night, host_name, rating, review_count, featured, is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbblogpost; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbblogpost (id, title, slug, excerpt, content, featured_image, author, tags, category, featured, views_count, is_published, published_at, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbblogsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbblogsection (id, subtitle, title, description, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbcontactsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbcontactsection (id, subtitle, title, description, contact_image, phone, email, address, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbexploresection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbexploresection (id, subtitle, title, description, is_active, updated_at, gallery_image_1, gallery_image_2, gallery_image_3, gallery_image_4, gallery_image_5, gallery_image_6, gallery_image_7, gallery_image_8) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbheroslide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbheroslide (id, subtitle, title, background_image, primary_button_text, primary_button_link, secondary_button_text, secondary_button_link, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbpropertysection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbpropertysection (id, subtitle, title, description, button_text, button_link, is_active, updated_at, background_image, section_image) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbteammember; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbteammember (id, name, "position", bio, image, facebook_url, twitter_url, linkedin_url, youtube_url, instagram_url, email, phone, experience_years, specialties, languages, featured, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbteamsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbteamsection (id, subtitle, title, description, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbtestimonial; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbtestimonial (id, reviewer_name, reviewer_title, reviewer_image, testimonial_text, rating, property_stayed, stay_date, featured, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airbnbtestimonialsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airbnbtestimonialsection (id, subtitle, title, description, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketaboutsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketaboutsection (id, subtitle, title, description, image1, image2, video_url, feature1_icon, feature1_title, feature1_description, feature2_icon, feature2_title, feature2_description, feature3_icon, feature3_title, feature3_description, button_text, button_link, is_active, updated_at, image3) FROM stdin;
\.


--
-- Data for Name: tourism_airticketagent; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketagent (id, name, "position", bio, image, email, phone, linkedin_url, twitter_url, facebook_url, experience_years, specialties, languages, featured, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketblogpost; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketblogpost (id, title, slug, excerpt, content, featured_image, author, category, tags, meta_description, featured, is_published, views_count, published_at, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketbrand; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketbrand (id, name, logo_image, website_url, description, brand_type, "order", is_active, created_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketcategory; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketcategory (id, name, slug, description, short_description, icon_class, image, features, price_range, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketcontact; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketcontact (id, title, subtitle, description, phone, email, address, office_hours, contact_image, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketdestination; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketdestination (id, name, slug, city, country, airport_code, description, short_description, main_image, destination_type, average_flight_time, starting_price, best_time_to_visit, popular_airlines, featured, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketgallery; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketgallery (id, title, description, image, featured, "order", is_active, created_at, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_airticketheroslide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketheroslide (id, title, subtitle, description, background_image, primary_button_text, primary_button_link, secondary_button_text, secondary_button_link, "order", is_active, created_at, updated_at, background_video, slide_type) FROM stdin;
\.


--
-- Data for Name: tourism_airticketservice; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketservice (id, name, description, short_description, icon_class, image, features, price, is_active, "order", created_at) FROM stdin;
\.


--
-- Data for Name: tourism_airticketsubheroslide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airticketsubheroslide (id, title, description, image, link_url, link_text, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airtickettestimonial; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airtickettestimonial (id, customer_name, customer_title, customer_image, testimonial_text, rating, trip_destination, trip_date, featured, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airtickettour; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airtickettour (id, name, slug, tour_type, description, short_description, main_image, price, duration_days, max_passengers, includes, excludes, featured, is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_airtickettour_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airtickettour_destinations (id, airtickettour_id, airticketdestination_id) FROM stdin;
\.


--
-- Data for Name: tourism_airtickettoursection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_airtickettoursection (id, subtitle, title, description, background_image, show_tour_packages, show_hotels, show_transport, tour_tab_label, hotel_tab_label, transport_tab_label, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_blog; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_blog (id, title, slug, content, excerpt, featured_image, tags, featured, views_count, is_published, published_at, created_at, updated_at, author_id, category_id) FROM stdin;
\.


--
-- Data for Name: tourism_blog_related_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_blog_related_destinations (id, blog_id, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_tour; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tour (id, name, slug, tour_type, description, short_description, main_image, price, duration_days, duration_nights, max_group_size, min_group_size, difficulty_level, includes, excludes, itinerary, departure_location, return_location, featured, rating, review_count, is_active, created_at, updated_at, age_restrictions, cancellation_policy, departure_time, hero_image, highlights, meeting_point, overview, physical_requirements, return_time, safety_information, what_to_bring, what_to_expect) FROM stdin;
1	Ultimate Kilimanjaro Adventure	ultimate-kilimanjaro-adventure	adventure	A comprehensive 7-day climbing expedition to the roof of Africa.	7-day Kilimanjaro climbing expedition with experienced guides.	/tours/images/kili-tour.jpg	2800.00	7	6	15	1	easy	Professional guide\nAll meals\nCamping equipment\nTransportation		Day 1: Arrival and briefing\nDay 2-3: Machame route ascent\nDay 4-5: Barranco and Karanga\nDay 6: Summit day\nDay 7: Descent and departure	Moshi	Moshi	t	0.00	0	t	2025-09-06 17:34:09.947733+00	2025-09-06 17:34:09.947738+00			\N						\N			
2	Zanzibar Beach Paradise	zanzibar-beach-paradise	beach	Relax on pristine beaches and explore Stone Town.	4-day beach vacation with cultural exploration.	/tours/images/zanzibar-tour.jpg	1200.00	4	3	15	1	easy	Beach resort accommodation\nDaily breakfast\nSpice tour\nStone Town tour		Day 1: Arrival and beach relaxation\nDay 2: Spice tour and snorkeling\nDay 3: Stone Town cultural tour\nDay 4: Beach time and departure	Zanzibar Airport	Zanzibar Airport	t	0.00	0	t	2025-09-06 17:34:09.951217+00	2025-09-06 17:34:09.951222+00			\N						\N			
3	Serengeti Wildlife Safari	serengeti-wildlife-safari	wildlife	Experience the great migration and Big Five wildlife.	6-day safari adventure in Serengeti National Park.	/tours/images/safari-tour.jpg	3500.00	6	5	15	1	easy	Safari vehicle and driver\nLodge accommodation\nAll meals\nPark fees\nProfessional guide		Day 1: Arrival Arusha\nDay 2-3: Central Serengeti\nDay 4-5: Northern Serengeti\nDay 6: Return to Arusha	Arusha	Arusha	f	0.00	0	t	2025-09-06 17:34:09.953167+00	2025-09-06 17:34:09.953179+00			\N						\N			
\.


--
-- Data for Name: tourism_blog_related_tours; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_blog_related_tours (id, blog_id, tour_id) FROM stdin;
\.


--
-- Data for Name: tourism_brandlogo; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_brandlogo (id, name, logo_image, website_url, description, "order", is_active, created_at) FROM stdin;
1	TripAdvisor		https://tripadvisor.com	Travel partner - TripAdvisor	1	t	2025-09-07 00:58:39.417817+00
2	Booking.com		https://booking.com	Travel partner - Booking.com	2	t	2025-09-07 00:58:39.420169+00
3	Expedia		https://expedia.com	Travel partner - Expedia	3	t	2025-09-07 00:58:39.421275+00
4	Airbnb		https://airbnb.com	Travel partner - Airbnb	4	t	2025-09-07 00:58:39.422457+00
5	Kayak		https://kayak.com	Travel partner - Kayak	5	t	2025-09-07 00:58:39.423565+00
6	Hotels.com		https://hotels.com	Travel partner - Hotels.com	6	t	2025-09-07 00:58:39.424959+00
\.


--
-- Data for Name: tourism_cartype; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_cartype (id, name, description, icon_class, features, typical_models, passenger_capacity, luggage_capacity, fuel_type, transmission, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_contact; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_contact (id, name, email, phone, subject, message, is_read, created_at) FROM stdin;
\.


--
-- Data for Name: tourism_counter; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_counter (id, title, count, suffix, icon_class, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_destinationimage; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_destinationimage (id, image, caption, is_featured, "order", destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_faq; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_faq (id, question, answer, "order", is_active, created_at, updated_at, category_id) FROM stdin;
\.


--
-- Data for Name: tourism_gallery; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_gallery (id, title, description, image, photographer, featured, "order", is_active, created_at, category_id, destination_id) FROM stdin;
1	Serengeti Wildlife	Amazing wildlife in Serengeti National Park	gallery/serengeti.jpg		t	1	t	2025-09-07 00:36:03.989712+00	1	\N
2	Mount Kilimanjaro Peak	The summit of Africa's highest mountain	gallery/kilimanjaro.jpg		t	2	t	2025-09-07 00:36:03.991362+00	1	\N
3	Zanzibar Beach	Crystal clear waters of Zanzibar	gallery/zanzibar.jpg		t	3	t	2025-09-07 00:36:03.991982+00	3	\N
4	Stone Town Architecture	Historic architecture in Stone Town	gallery/stonetown.jpg		t	4	t	2025-09-07 00:36:03.992695+00	2	\N
5	Safari Adventure	Exciting safari moments	gallery/safari.jpg		t	5	t	2025-09-07 00:36:03.993548+00	4	\N
6	Tropical Paradise	Beautiful tropical scenery and palm trees	gallery/tropical.jpg		t	6	t	2025-09-07 00:46:19.176317+00	3	\N
7	Adventure Hiking	Exciting mountain hiking adventures	gallery/hiking.jpg		t	7	t	2025-09-07 00:46:19.178897+00	6	\N
\.


--
-- Data for Name: tourism_heroslide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_heroslide (id, title, subtitle, description, background_image, primary_button_text, primary_button_link, secondary_button_text, secondary_button_link, "order", is_active, created_at, updated_at) FROM stdin;
2	Explore Amazing Tanzania	Adventure Awaits	Discover the beauty of Tanzania with our expertly crafted tours and adventures.	hero_slides/hero1.jpg	Explore Tours	/tour	Our Services	/service	1	t	2025-09-07 00:35:04.974365+00	2025-09-07 00:35:04.974382+00
3	Climb Mount Kilimanjaro	Reach New Heights	Conquer Africa's highest peak with professional guides and support.	hero_slides/hero2.jpg	Book Climbing	/tour	Learn More	/about	2	t	2025-09-07 00:35:04.975457+00	2025-09-07 00:35:04.975462+00
4	Safari Adventures	Wildlife Experience	Witness the great migration and amazing wildlife in their natural habitat.	hero_slides/hero3.jpg	Safari Tours	/tour	Destinations	/destination	3	t	2025-09-07 00:35:04.976042+00	2025-09-07 00:35:04.976047+00
5	Zanzibar Paradise	Beach & Culture	Relax on pristine beaches and explore rich cultural heritage.	hero_slides/hero4.jpg	Beach Tours	/tour	Accommodation	/accommodation	4	t	2025-09-07 00:35:04.976569+00	2025-09-07 00:35:04.976574+00
\.


--
-- Data for Name: tourism_navigation; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_navigation (id, title, slug, link_type, url, icon_class, css_class, "order", is_active, open_in_new_tab, highlight, show_badge, badge_text, created_at, updated_at, parent_id) FROM stdin;
2	Ticketing	ticketing	internal	https://dzsoftech.net/tours/home-agency			0	t	f	f	f		2025-09-07 01:28:08.734824+00	2025-09-07 01:37:37.128542+00	1
1	Services	services	dropdown				0	t	f	f	f		2025-09-07 01:26:27.95174+00	2025-09-07 01:41:01.774435+00	\N
3	Air BnB	air-bnb	internal	https://dzsoftech.net/tours/home-yacht			0	t	f	f	f		2025-09-07 01:41:32.520652+00	2025-09-07 01:41:32.520661+00	1
4	Packages	packages	internal	https://dzsoftech.net/tours/home-tour			0	t	f	f	f		2025-09-07 01:43:24.563318+00	2025-09-07 01:43:24.563328+00	1
5	About Us	about-us	internal	https://dzsoftech.net/tours/about			0	t	f	f	f		2025-09-07 01:46:05.451744+00	2025-09-07 01:46:05.451753+00	\N
\.


--
-- Data for Name: tourism_newslettersubscription; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_newslettersubscription (id, email, is_active, subscribed_at, unsubscribed_at) FROM stdin;
\.


--
-- Data for Name: tourism_packagetype; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_packagetype (id, name, description, icon_class, target_audience, typical_duration, includes, highlights, min_group_size, max_group_size, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_pricing; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_pricing (id, name, plan_type, description, features, price, duration, popular, is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_resort; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_resort (id, name, slug, description, short_description, address, star_rating, main_image, price_per_night, total_rooms, amenities, policies, check_in_time, check_out_time, contact_phone, contact_email, website, featured, rating, review_count, is_active, created_at, updated_at, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_review; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_review (id, content_type, object_id, reviewer_name, reviewer_email, rating, title, comment, is_approved, created_at) FROM stdin;
\.


--
-- Data for Name: tourism_service; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_service (id, name, slug, service_type, description, short_description, main_image, price, duration, features, terms_conditions, contact_info, featured, rating, review_count, is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_service_available_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_service_available_destinations (id, service_id, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_servicetype; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_servicetype (id, name, icon_class, description, is_active, "order", created_at, updated_at) FROM stdin;
1	Package	fa-briefcase	Complete travel packages including tours, accommodation, and activities	t	1	2025-09-07 00:23:01.697223+00	2025-09-07 00:23:01.697245+00
2	Hotel	fa-bed	Hotel and accommodation booking services	t	2	2025-09-07 00:23:01.698871+00	2025-09-07 00:23:01.698878+00
3	Air Ticket	fa-plane	Flight booking and air ticket services	t	3	2025-09-07 00:23:01.699623+00	2025-09-07 00:23:01.699628+00
4	Car	fa-car	Car rental and transportation services	t	4	2025-09-07 00:23:01.700225+00	2025-09-07 00:23:01.70023+00
5	AirBnB	fa-home	Airbnb and vacation rental services	t	5	2025-09-07 00:23:01.700805+00	2025-09-07 00:23:01.700809+00
\.


--
-- Data for Name: tourism_shopitem; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_shopitem (id, name, slug, item_type, description, short_description, main_image, price, discount_price, stock_quantity, sku, weight, dimensions, material, featured, rating, review_count, is_active, created_at, updated_at, category_id) FROM stdin;
\.


--
-- Data for Name: tourism_sitesettings; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_sitesettings (id, site_name, site_tagline, site_description, logo, footer_logo, favicon, contact_phone_1, contact_phone_2, contact_email_1, contact_email_2, contact_address, business_hours, facebook_url, twitter_url, instagram_url, linkedin_url, whatsapp_url, youtube_url, newsletter_title, newsletter_description, footer_about_text, footer_copyright, meta_title, meta_description, meta_keywords, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_socialmedialink; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_socialmedialink (id, name, platform, url, icon_class, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_socialmediapost; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_socialmediapost (id, title, image, post_url, platform, is_featured, is_active, "order", posted_date, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_testimonial; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_testimonial (id, reviewer_name, reviewer_title, reviewer_image, testimonial_text, rating, featured, "order", is_active, created_at, updated_at, related_destination_id, related_tour_id) FROM stdin;
1	Sarah Johnson	Adventure Traveler	testimonials/sarah.jpg	Amazing experience climbing Kilimanjaro! The guides were professional and the views were breathtaking.	5	t	1	t	2025-09-07 00:36:37.557892+00	2025-09-07 00:36:37.557909+00	\N	\N
2	Michael Brown	Wildlife Enthusiast	testimonials/michael.jpg	The Serengeti safari exceeded all expectations. We saw the Big Five and the great migration!	5	t	2	t	2025-09-07 00:36:37.560164+00	2025-09-07 00:36:37.560172+00	\N	\N
3	Emma Wilson	Beach Lover	testimonials/emma.jpg	Zanzibar was paradise! Crystal clear waters, white sand beaches, and amazing local culture.	5	t	3	t	2025-09-07 00:36:37.560891+00	2025-09-07 00:36:37.560898+00	\N	\N
4	David Chen	Cultural Explorer	testimonials/david.jpg	The cultural tours in Stone Town were fascinating. Rich history and wonderful local guides.	5	t	4	t	2025-09-07 00:36:37.561577+00	2025-09-07 00:36:37.561581+00	\N	\N
5	Lisa Anderson	Family Traveler	testimonials/lisa.jpg	Perfect family vacation! Kids loved the wildlife and we adults enjoyed the luxury accommodations.	5	t	5	t	2025-09-07 00:36:37.56216+00	2025-09-07 00:36:37.562164+00	\N	\N
\.


--
-- Data for Name: tourism_tour_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tour_destinations (id, tour_id, destination_id) FROM stdin;
1	1	1
2	2	2
3	3	3
\.


--
-- Data for Name: tourism_touraboutsection; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_touraboutsection (id, subtitle, title, description, image1, image2, image3, video_url, feature1_icon, feature1_title, feature1_description, feature2_icon, feature2_title, feature2_description, feature3_icon, feature3_title, feature3_description, button_text, button_link, is_active, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_tourcategory; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourcategory (id, name, slug, description, short_description, icon_class, image, features, price_range, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_tourdestination; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourdestination (id, name, slug, country, city, description, short_description, main_image, starting_price, tour_count, best_time_to_visit, popular_activities, featured, is_active, "order", created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_tourgallery; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourgallery (id, title, description, image, featured, "order", is_active, created_at, destination_id, tour_id) FROM stdin;
\.


--
-- Data for Name: tourism_tourguide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourguide (id, first_name, last_name, slug, bio, experience_years, languages, profile_image, contact_phone, contact_email, hourly_rate, daily_rate, certifications, rating, review_count, is_active, created_at, updated_at) FROM stdin;
1	John	Safari	john-safari	Experienced safari guide with 10+ years in wildlife tourism.	10	en,sw	tour_guides/guide1.jpg		john@tourguide.com	50.00	300.00		0.00	0	t	2025-09-07 00:36:03.985084+00	2025-09-07 00:36:03.985098+00
2	Maria	Mountain	maria-mountain	Expert mountain climbing guide specializing in Kilimanjaro expeditions.	8	en,sw,de	tour_guides/guide2.jpg		maria@tourguide.com	60.00	400.00		0.00	0	t	2025-09-07 00:36:03.986893+00	2025-09-07 00:36:03.986897+00
3	Ahmed	Cultural	ahmed-cultural	Cultural heritage expert and history enthusiast.	12	en,sw,ar	tour_guides/guide3.jpg		ahmed@tourguide.com	45.00	280.00		0.00	0	t	2025-09-07 00:36:03.987633+00	2025-09-07 00:36:03.987637+00
4	Grace	Beach	grace-beach	Beach and marine activities specialist.	6	en,sw	tour_guides/guide4.jpg		grace@tourguide.com	40.00	250.00		0.00	0	t	2025-09-07 00:36:03.988282+00	2025-09-07 00:36:03.988287+00
\.


--
-- Data for Name: tourism_tourguide_destinations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourguide_destinations (id, tourguide_id, destination_id) FROM stdin;
\.


--
-- Data for Name: tourism_tourguide_specializations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourguide_specializations (id, tourguide_id, category_id) FROM stdin;
\.


--
-- Data for Name: tourism_tourguideprofile; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourguideprofile (id, name, "position", bio, image, email, phone, linkedin_url, twitter_url, facebook_url, instagram_url, experience_years, specialties, languages, featured, "order", is_active, created_at, updated_at) FROM stdin;
\.


--
-- Data for Name: tourism_tourguideprofile_tour_categories; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourguideprofile_tour_categories (id, tourguideprofile_id, tourcategory_id) FROM stdin;
\.


--
-- Data for Name: tourism_tourheroslide; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourheroslide (id, title, subtitle, description, slide_type, background_image, background_video, primary_button_text, primary_button_link, secondary_button_text, secondary_button_link, "order", is_active, created_at, updated_at) FROM stdin;
1	The best Holiday	Welcome to Our Tour Packages	Trip to Zanzibar	image	tour/hero/slider6.jpg		Book Tour				0	t	2025-09-07 00:09:55.73704+00	2025-09-07 00:09:55.737049+00
\.


--
-- Data for Name: tourism_touroffer; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_touroffer (id, title, subtitle, main_title, price, original_price, discount_percentage, image, offer_expires_at, description, button_text, button_link, is_active, featured, "order", created_at, updated_at, related_destination_id, related_tour_id) FROM stdin;
\.


--
-- Data for Name: tourism_tourservice; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourservice (id, name, description, short_description, icon_class, image, features, price, is_active, "order", created_at) FROM stdin;
\.


--
-- Data for Name: tourism_tourtestimonial; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tourism_tourtestimonial (id, customer_name, customer_title, customer_image, testimonial_text, rating, tour_destination, tour_date, featured, "order", is_active, created_at, updated_at, tour_taken_id) FROM stdin;
\.


--
-- Name: auth_group_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_id_seq', 1, false);


--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_permissions_id_seq', 1, false);


--
-- Name: auth_permission_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_permission_id_seq', 304, true);


--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_groups_id_seq', 1, false);


--
-- Name: auth_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_id_seq', 2, true);


--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_user_permissions_id_seq', 1, false);


--
-- Name: django_admin_log_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_admin_log_id_seq', 15, true);


--
-- Name: django_content_type_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_content_type_id_seq', 76, true);


--
-- Name: django_migrations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_migrations_id_seq', 39, true);


--
-- Name: tourism_aboutpage_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_aboutpage_id_seq', 1, false);


--
-- Name: tourism_aboutsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_aboutsection_id_seq', 1, false);


--
-- Name: tourism_accommodation_amenities_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodation_amenities_id_seq', 1, false);


--
-- Name: tourism_accommodation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodation_id_seq', 1, false);


--
-- Name: tourism_accommodationbooking_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodationbooking_id_seq', 1, false);


--
-- Name: tourism_accommodationimage_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodationimage_id_seq', 1, false);


--
-- Name: tourism_accommodationlocation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodationlocation_id_seq', 1, false);


--
-- Name: tourism_accommodationtype_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_accommodationtype_id_seq', 1, false);


--
-- Name: tourism_activity_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_activity_destinations_id_seq', 1, false);


--
-- Name: tourism_activity_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_activity_id_seq', 1, false);


--
-- Name: tourism_airbnbaboutsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbaboutsection_id_seq', 1, false);


--
-- Name: tourism_airbnbaccommodation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbaccommodation_id_seq', 1, false);


--
-- Name: tourism_airbnbblogpost_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbblogpost_id_seq', 1, false);


--
-- Name: tourism_airbnbblogsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbblogsection_id_seq', 1, false);


--
-- Name: tourism_airbnbcontactsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbcontactsection_id_seq', 1, false);


--
-- Name: tourism_airbnbexploresection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbexploresection_id_seq', 1, false);


--
-- Name: tourism_airbnbheroslide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbheroslide_id_seq', 1, false);


--
-- Name: tourism_airbnbpropertysection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbpropertysection_id_seq', 1, false);


--
-- Name: tourism_airbnbteammember_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbteammember_id_seq', 1, false);


--
-- Name: tourism_airbnbteamsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbteamsection_id_seq', 1, false);


--
-- Name: tourism_airbnbtestimonial_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbtestimonial_id_seq', 1, false);


--
-- Name: tourism_airbnbtestimonialsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airbnbtestimonialsection_id_seq', 1, false);


--
-- Name: tourism_airticketaboutsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketaboutsection_id_seq', 1, false);


--
-- Name: tourism_airticketagent_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketagent_id_seq', 1, false);


--
-- Name: tourism_airticketblogpost_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketblogpost_id_seq', 1, false);


--
-- Name: tourism_airticketbrand_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketbrand_id_seq', 1, false);


--
-- Name: tourism_airticketcategory_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketcategory_id_seq', 1, false);


--
-- Name: tourism_airticketcontact_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketcontact_id_seq', 1, false);


--
-- Name: tourism_airticketdestination_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketdestination_id_seq', 1, false);


--
-- Name: tourism_airticketgallery_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketgallery_id_seq', 1, false);


--
-- Name: tourism_airticketheroslide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketheroslide_id_seq', 1, false);


--
-- Name: tourism_airticketservice_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketservice_id_seq', 1, false);


--
-- Name: tourism_airticketsubheroslide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airticketsubheroslide_id_seq', 1, false);


--
-- Name: tourism_airtickettestimonial_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airtickettestimonial_id_seq', 1, false);


--
-- Name: tourism_airtickettour_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airtickettour_destinations_id_seq', 1, false);


--
-- Name: tourism_airtickettour_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airtickettour_id_seq', 1, false);


--
-- Name: tourism_airtickettoursection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_airtickettoursection_id_seq', 1, false);


--
-- Name: tourism_amenity_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_amenity_id_seq', 1, false);


--
-- Name: tourism_blog_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_blog_id_seq', 1, false);


--
-- Name: tourism_blog_related_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_blog_related_destinations_id_seq', 1, false);


--
-- Name: tourism_blog_related_tours_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_blog_related_tours_id_seq', 1, false);


--
-- Name: tourism_brandlogo_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_brandlogo_id_seq', 6, true);


--
-- Name: tourism_cartype_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_cartype_id_seq', 1, false);


--
-- Name: tourism_category_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_category_id_seq', 6, true);


--
-- Name: tourism_contact_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_contact_id_seq', 1, false);


--
-- Name: tourism_counter_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_counter_id_seq', 1, false);


--
-- Name: tourism_destination_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_destination_id_seq', 3, true);


--
-- Name: tourism_destinationimage_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_destinationimage_id_seq', 1, false);


--
-- Name: tourism_faq_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_faq_id_seq', 1, false);


--
-- Name: tourism_gallery_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_gallery_id_seq', 7, true);


--
-- Name: tourism_heroslide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_heroslide_id_seq', 5, true);


--
-- Name: tourism_navigation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_navigation_id_seq', 5, true);


--
-- Name: tourism_newslettersubscription_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_newslettersubscription_id_seq', 1, false);


--
-- Name: tourism_packagetype_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_packagetype_id_seq', 1, false);


--
-- Name: tourism_pricing_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_pricing_id_seq', 1, false);


--
-- Name: tourism_resort_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_resort_id_seq', 1, false);


--
-- Name: tourism_review_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_review_id_seq', 1, false);


--
-- Name: tourism_service_available_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_service_available_destinations_id_seq', 1, false);


--
-- Name: tourism_service_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_service_id_seq', 1, false);


--
-- Name: tourism_servicetype_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_servicetype_id_seq', 5, true);


--
-- Name: tourism_shopitem_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_shopitem_id_seq', 1, false);


--
-- Name: tourism_sitesettings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_sitesettings_id_seq', 1, false);


--
-- Name: tourism_socialmedialink_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_socialmedialink_id_seq', 1, false);


--
-- Name: tourism_socialmediapost_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_socialmediapost_id_seq', 1, false);


--
-- Name: tourism_testimonial_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_testimonial_id_seq', 5, true);


--
-- Name: tourism_tour_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tour_destinations_id_seq', 3, true);


--
-- Name: tourism_tour_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tour_id_seq', 3, true);


--
-- Name: tourism_touraboutsection_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_touraboutsection_id_seq', 1, false);


--
-- Name: tourism_tourcategory_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourcategory_id_seq', 1, false);


--
-- Name: tourism_tourdestination_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourdestination_id_seq', 1, false);


--
-- Name: tourism_tourgallery_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourgallery_id_seq', 1, false);


--
-- Name: tourism_tourguide_destinations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourguide_destinations_id_seq', 1, false);


--
-- Name: tourism_tourguide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourguide_id_seq', 4, true);


--
-- Name: tourism_tourguide_specializations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourguide_specializations_id_seq', 1, false);


--
-- Name: tourism_tourguideprofile_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourguideprofile_id_seq', 1, false);


--
-- Name: tourism_tourguideprofile_tour_categories_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourguideprofile_tour_categories_id_seq', 1, false);


--
-- Name: tourism_tourheroslide_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourheroslide_id_seq', 1, true);


--
-- Name: tourism_touroffer_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_touroffer_id_seq', 1, false);


--
-- Name: tourism_tourservice_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourservice_id_seq', 1, false);


--
-- Name: tourism_tourtestimonial_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tourism_tourtestimonial_id_seq', 1, false);


--
-- PostgreSQL database dump complete
--

